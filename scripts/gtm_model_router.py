#!/usr/bin/env python3
"""GTM-OS model router: discover models, collect effort values, route agents to a model and effort.

Standard library only, Python 3.8+. One file, works on Windows, macOS and Linux.

Commands
  status          show registry age, the 3-month refresh schedule and what is due
  refresh         fetch every source, merge, validate and write the registry
  ensure-fresh    refresh only when due or on a new install (safe for session hooks)
  detect          show which harness is running and which models it can use
  models          list registry models (filter by vendor or tier)
  route           pick model and effort for an agent or tier in this environment
  feedback        record a gate result so routing adjusts itself
  import-arena    load a leaderboard snapshot from a JSON file

Safety: network access is limited to the allowlisted hosts below; API keys are read from the
environment only to call the provider that owns them, are never printed, never written to disk and
only used with --probe. Credential files (auth.json, .env) are never opened.
"""
import argparse
import calendar
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

VERSION = "1.2.0"
SCHEMA_VERSION = 1
PERIOD_MONTHS = 3
EFFORT_ORDER = ["none", "minimal", "low", "medium", "high", "xhigh", "max"]
TIER_ORDER = ["bulk", "routine", "writing", "reasoning", "top"]
USER_AGENT = "gtm-os-model-router/" + VERSION
MAX_BYTES = 40 * 1024 * 1024
RETRY_AFTER_HOURS = 6

SCRIPT = Path(__file__).resolve()
ROOT = SCRIPT.parent.parent
SEED = ROOT / "skills" / "gtm-os" / "references" / "model-registry.json"
MATRIX = ROOT / "skills" / "gtm-os" / "references" / "model-matrix.json"

SOURCES = {
    "modelsdev": "https://models.dev/api.json",
    "openrouter": "https://openrouter.ai/api/v1/models",
    "claude_overview": "https://platform.claude.com/docs/en/about-claude/models/overview.md",
    "claude_effort": "https://platform.claude.com/docs/en/build-with-claude/effort.md",
    "openai_index": "https://developers.openai.com/api/docs/models.md",
    "arena": "https://arena.ai/leaderboard",
}
OPENAI_PAGE = "https://developers.openai.com/api/docs/models/{}.md"
ALLOWED_HOSTS = {
    "models.dev", "openrouter.ai", "platform.claude.com", "developers.openai.com", "arena.ai",
    "api.anthropic.com", "api.openai.com", "generativelanguage.googleapis.com", "api.x.ai",
    "api.mistral.ai", "api.deepseek.com", "api.groq.com",
}
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "[::1]"}
FIRST_PARTY = {"anthropic", "openai", "google", "xai", "mistral", "deepseek", "meta", "cohere",
               "alibaba", "qwen", "moonshotai", "zai", "zhipuai", "minimax", "amazon", "microsoft", "nvidia"}
KEEP_VENDORS = FIRST_PARTY | {"perplexity", "ai21", "tencent", "bytedance", "baidu", "inception", "stepfun", "xiaomi"}
VENDOR_ALIAS = {"x-ai": "xai", "mistralai": "mistral", "meta-llama": "meta", "z-ai": "zai", "google-vertex": "google",
                "gemini": "google", "qwen": "alibaba", "moonshot": "moonshotai", "amazon-bedrock": "amazon"}


def fix_vendor(key):
    if "/" not in key:
        return key
    v, rest = key.split("/", 1)
    return VENDOR_ALIAS.get(v, v) + "/" + rest
# API key environment variable -> (provider, models endpoint, header builder name)
PROVIDER_KEYS = {
    "ANTHROPIC_API_KEY": ("anthropic", "https://api.anthropic.com/v1/models", "anthropic"),
    "OPENAI_API_KEY": ("openai", "https://api.openai.com/v1/models", "bearer"),
    "XAI_API_KEY": ("xai", "https://api.x.ai/v1/models", "bearer"),
    "MISTRAL_API_KEY": ("mistral", "https://api.mistral.ai/v1/models", "bearer"),
    "DEEPSEEK_API_KEY": ("deepseek", "https://api.deepseek.com/models", "bearer"),
    "GROQ_API_KEY": ("groq", "https://api.groq.com/openai/v1/models", "bearer"),
    "GEMINI_API_KEY": ("google", "https://generativelanguage.googleapis.com/v1beta/openai/models", "bearer"),
    "GOOGLE_API_KEY": ("google", "https://generativelanguage.googleapis.com/v1beta/openai/models", "bearer"),
    "OPENROUTER_API_KEY": ("openrouter", "https://openrouter.ai/api/v1/models", "bearer"),
}

# ----------------------------------------------------------------------------- helpers


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s):
    if not s:
        return None
    s = s.strip().replace("Z", "+00:00")
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        try:
            t = dt.datetime.strptime(s[:10], "%Y-%m-%d")
        except ValueError:
            return None
    if t.tzinfo is None:
        t = t.replace(tzinfo=dt.timezone.utc)
    return t


def add_months(t, n):
    """Calendar-month addition, clamping the day (31 Aug + 6 months = end of Feb)."""
    m = t.month - 1 + n
    y, mo = t.year + m // 12, m % 12 + 1
    d = min(t.day, calendar.monthrange(y, mo)[1])
    return t.replace(year=y, month=mo, day=d)


def period_bounds(created, now, months=PERIOD_MONTHS):
    """Return (start of the current period, start of the next). Periods are created_at + k*months."""
    k = 0
    while add_months(created, (k + 1) * months) <= now:
        k += 1
        if k > 4000:
            break
    return add_months(created, k * months), add_months(created, (k + 1) * months)


def home_dir():
    h = os.environ.get("GTM_OS_HOME")
    return Path(h).expanduser() if h else Path.home() / ".gtm-os"


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp, str(path))
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def norm_id(s):
    """Normalise a model id so the same model matches across sources."""
    s = (s or "").strip().lower()
    s = re.sub(r"@.*$", "", s)
    s = re.sub(r":.*$", "", s)
    s = s.replace(".", "-").replace("_", "-").replace(" ", "-")
    s = re.sub(r"-20\d{6}$", "", s)
    s = re.sub(r"-latest$", "", s)
    return s


def slug_name(display):
    return norm_id(re.sub(r"[^A-Za-z0-9.]+", "-", display).strip("-"))


def strip_vendor(key):
    return key.split("/", 1)[1] if "/" in key else key


def money(s):
    m = re.search(r"\$\s*([\d,]*\.?\d+)", s or "")
    return float(m.group(1).replace(",", "")) if m else None


def size_tokens(s):
    m = re.search(r"([\d.,]+)\s*([MK])", s or "", re.I)
    if not m:
        m2 = re.search(r"([\d,]{5,})", s or "")
        return int(m2.group(1).replace(",", "")) if m2 else None
    v = float(m.group(1).replace(",", ""))
    return int(v * (1_000_000 if m.group(2).upper() == "M" else 1000))


# ----------------------------------------------------------------------------- network


class FetchError(Exception):
    pass


def host_ok(url, allow_local=False):
    from urllib.parse import urlparse
    u = urlparse(url)
    host = (u.hostname or "").lower()
    if host in LOCAL_HOSTS:
        return allow_local and u.scheme in ("http", "https")
    return u.scheme == "https" and host in ALLOWED_HOSTS


def http_get(url, timeout=30, headers=None, allow_local=False):
    if not host_ok(url, allow_local):
        raise FetchError("blocked host: " + url)
    h = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        raise FetchError("HTTP %s" % e.code)
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise FetchError(type(e).__name__ + ": " + str(e)[:120])
    if len(body) > MAX_BYTES:
        raise FetchError("response too large")
    return body


# ----------------------------------------------------------------------------- source adapters
# Each adapter returns {key: partial_record}. Partial records only hold fields the source states.


def cutoff_days(now, days=540):
    return (now - dt.timedelta(days=days)).strftime("%Y-%m-%d")


def parse_modelsdev(data, now):
    out = {}
    cut = cutoff_days(now)
    for pid, p in data.items():
        if not isinstance(p, dict):
            continue
        for mid, m in (p.get("models") or {}).items():
            if not isinstance(m, dict):
                continue
            if "text" not in ((m.get("modalities") or {}).get("output") or []):
                continue
            rel = m.get("release_date") or ""
            canon = m.get("canonical_model_id") or ""
            key = fix_vendor(norm_id(canon)) if canon else fix_vendor(norm_id(pid + "/" + mid))
            vendor = key.split("/")[0] if "/" in key else pid
            if vendor not in KEEP_VENDORS or not m.get("tool_call"):
                continue
            if rel and rel < cut and vendor not in ("anthropic", "openai"):
                continue
            efforts, toggle = None, False
            for o in m.get("reasoning_options") or []:
                if o.get("type") == "effort":
                    efforts = [v for v in o.get("values", []) if v in EFFORT_ORDER]
                if o.get("type") == "toggle":
                    toggle = True
            cost = m.get("cost") or {}
            lim = m.get("limit") or {}
            rec = {
                "id": re.sub(r"@.*$", "", mid), "vendor": vendor, "name": m.get("name"),
                "family": m.get("family"), "released": rel or None,
                "reasoning": bool(m.get("reasoning")), "effort_values": efforts, "effort_toggle": toggle,
                "price_in": cost.get("input"), "price_out": cost.get("output"),
                "context": lim.get("context"), "max_output": lim.get("output"),
                "tool_call": bool(m.get("tool_call")), "open_weights": bool(m.get("open_weights")),
                "_provider": pid, "_first_party": pid == vendor or fix_vendor(pid + "/x").split("/")[0] == vendor,
            }
            cur = out.get(key)
            if cur is None:
                rec["providers"] = [pid]
                out[key] = rec
            else:
                if pid not in cur["providers"]:
                    cur["providers"].append(pid)
                if rec["_first_party"] and not cur["_first_party"]:
                    rec["providers"] = cur["providers"]
                    out[key] = rec
    for r in out.values():
        r["providers"] = sorted(r["providers"])[:14]
        r.pop("_provider", None)
        r.pop("_first_party", None)
    return out


def parse_openrouter(data, now):
    out = {}
    cut = int((now - dt.timedelta(days=540)).timestamp())
    for m in data.get("data", []):
        mid = m.get("id", "")
        if ":" in mid or "text" not in ((m.get("architecture") or {}).get("output_modalities") or ["text"]):
            continue
        if (m.get("created") or 0) < cut:
            continue
        pr = m.get("pricing") or {}
        try:
            pin = float(pr.get("prompt")) * 1e6
            pout = float(pr.get("completion")) * 1e6
        except (TypeError, ValueError):
            pin = pout = None
        params = m.get("supported_parameters") or []
        key = fix_vendor(norm_id(mid))
        if key.split("/")[0] not in KEEP_VENDORS or "tools" not in params:
            continue
        out[key] = {
            "id": mid.split("/", 1)[-1], "vendor": key.split("/")[0], "name": m.get("name"),
            "released": dt.datetime.fromtimestamp(m["created"], dt.timezone.utc).strftime("%Y-%m-%d") if m.get("created") else None,
            "price_in": round(pin, 6) if pin is not None else None,
            "price_out": round(pout, 6) if pout is not None else None,
            "context": m.get("context_length"), "reasoning": "reasoning" in params or "include_reasoning" in params,
            "or_effort": "reasoning_effort" in params, "tool_call": "tools" in params,
        }
    return out


def md_table(text, header_prefix):
    """Yield rows (list of cell strings) of the first markdown table whose header starts with prefix."""
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if ln.strip().startswith(header_prefix):
            hdr = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows = []
            for ln2 in lines[i + 2:]:
                if not ln2.strip().startswith("|"):
                    break
                rows.append([c.strip() for c in ln2.strip().strip("|").split("|")])
            return hdr, rows
    return None, []


def clean_cell(c):
    c = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", c)
    return c.replace("`", "").strip()


def parse_claude_overview(text):
    out = {}
    hdr, rows = md_table(text, "| Feature |")
    if hdr:
        names = [clean_cell(h) for h in hdr[1:]]
        by_label = {clean_cell(r[0]): r[1:] for r in rows if r}
        ids = by_label.get("Claude API ID", [])
        for i, name in enumerate(names):
            if i >= len(ids):
                continue
            mid = clean_cell(ids[i])
            rec = {"id": mid, "vendor": "anthropic", "name": name, "status_doc": "latest", "reasoning": True}
            for label, field in (("Default effort", "effort_default"),):
                v = by_label.get(label, [])
                if i < len(v):
                    rec[field] = clean_cell(v[i]).lower()
            pr = by_label.get("Pricing", [])
            if i < len(pr):
                nums = re.findall(r"\$\s*([\d.]+)", pr[i])
                if len(nums) >= 2:
                    rec["price_in"], rec["price_out"] = float(nums[0]), float(nums[1])
            for label, field in (("Context window", "context"), ("Max output", "max_output")):
                v = by_label.get(label, [])
                if i < len(v):
                    rec[field] = size_tokens(v[i])
            out[norm_id("anthropic/" + mid)] = rec
    hdr2, rows2 = md_table(text, "| Model | Capabilities: Context window")
    for r in rows2:
        if len(r) < 5:
            continue
        name = clean_cell(re.sub(r"\(limited availability\)", "", r[0]))
        name = re.sub(r"\(.*?\)", "", name).strip()
        if re.search(r"bedrock|vertex|google cloud|azure|foundry", name, re.I):
            continue  # platform notes, not models
        key = norm_id("anthropic/" + slug_name(name))
        rec = out.setdefault(key, {"id": slug_name(name), "vendor": "anthropic", "name": name, "reasoning": True})
        rec.setdefault("context", size_tokens(r[1]))
        rec.setdefault("max_output", size_tokens(r[2]))
        rec.setdefault("price_in", money(r[3]))
        rec.setdefault("price_out", money(r[4]))
    return out


def split_names(s):
    s = re.sub(r",?\s+and\s+", ", ", s.strip().rstrip("."))
    return [x.strip() for x in s.split(",") if x.strip()]


def parse_claude_effort(text):
    """Return {key: {effort_values:[...], effort_default:?}} from the level table and default sentences."""
    levels = {}
    for lv in ("max", "xhigh", "high", "medium", "low"):
        m = re.search(r"\|\s*`%s`\s*\|(.*?)\|" % lv, text)
        if not m:
            continue
        av = re.search(r"Available on ([^|]+?)\.(?:\s|$)", m.group(1) + " ")
        if av:
            for n in split_names(av.group(1)):
                levels.setdefault(norm_id("anthropic/" + slug_name(n)), set()).add(lv)
    out = {}
    for key, have in levels.items():
        have = set(have) | {"low", "medium", "high"}
        out[key] = {"effort_values": [e for e in EFFORT_ORDER if e in have], "vendor": "anthropic"}
    md = re.search(r"\|\s*`medium`\s*\|[^|]*?default on ([^|]+?)\.\s*\|", text)
    medium_default = {norm_id("anthropic/" + slug_name(n)) for n in split_names(md.group(1))} if md else set()
    for key, rec in out.items():
        rec["effort_default"] = "medium" if key in medium_default else "high"
    return out


def parse_openai_index(text):
    out = {}
    featured_end = text.find("## Browse our full catalog")
    for m in re.finditer(r"^- \[(.+?)\]\(/api/docs/models/([\w.\-]+?)(?:\.md)?\): (.*)$", text, re.M):
        name, mid, desc = m.group(1), m.group(2), m.group(3)
        if not re.match(r"(gpt-[\d]|o\d|chat-latest)", mid):
            continue
        feat = featured_end < 0 or m.start() < featured_end
        if norm_id("openai/" + mid) in out:
            continue  # featured list comes first; the full catalog repeats it
        out[norm_id("openai/" + mid)] = {
            "id": mid, "vendor": "openai", "name": name,
            "status_doc": "latest" if feat else ("previous" if re.search(r"previous|legacy|deprecated", desc, re.I) else "listed"),
        }
    rec = re.search(r"use \[([^\]]+)\]\(/api/docs/models/([\w.\-]+)\)", text)
    return out, (rec.group(2) if rec else None)


def parse_openai_page(text):
    rec = {"vendor": "openai"}
    m = re.search(r"Model ID:\s*`([^`]+)`", text)
    if m:
        rec["id"] = m.group(1)
    m = re.search(r"([\d,]{6,}) context window", text)
    if m:
        rec["context"] = int(m.group(1).replace(",", ""))
    m = re.search(r"([\d,]{4,}) max output tokens", text)
    if m:
        rec["max_output"] = int(m.group(1).replace(",", ""))
    pin = re.search(r"\|\s*Input\s*\|\s*\$([\d.]+)", text)
    pout = re.search(r"\|\s*Output\s*\|\s*\$([\d.]+)", text)
    if pin and pout:
        rec["price_in"], rec["price_out"] = float(pin.group(1)), float(pout.group(1))
    rec["reasoning"] = "Reasoning token support" in text or "reasoning" in text.lower()
    flat = re.sub(r"\s+", " ", text)
    m = re.search(r"reasoning\.effort`? supports ([^.]*?)\.", flat)
    if m:
        vals = re.findall(r"`(none|minimal|low|medium|high|xhigh|max)`", m.group(1))
        if vals:
            rec["effort_values"] = [e for e in EFFORT_ORDER if e in vals]
        d = re.search(r"`(\w+)` \(default\)", m.group(1))
        if d:
            rec["effort_default"] = d.group(1)
    rej = re.findall(r"rejects[^.]*?(?:effort|reasoning)[^.]*?`(none|minimal|low)`", flat)
    if rej:
        rec["effort_rejects"] = sorted(set(rej))
    return rec


# ----------------------------------------------------------------------------- registry


def empty_registry(now):
    t = iso(now)
    return {
        "schema_version": SCHEMA_VERSION, "tool_version": VERSION,
        "created_at": t, "last_refreshed_at": None, "refresh_period_months": PERIOD_MONTHS,
        "refresh_policy": "Refreshed at install on a new machine and once every 3 calendar months counted from created_at.",
        "sources": {}, "models": {}, "curated": {}, "arena": {}, "conflicts": [], "refresh_log": [],
    }


PRIORITY = {  # field -> source order, first stated value wins
    "id": ["claude_overview", "openai_page", "openai_index", "modelsdev", "openrouter"],
    "price_in": ["claude_overview", "openai_page", "modelsdev", "openrouter"],
    "price_out": ["claude_overview", "openai_page", "modelsdev", "openrouter"],
    "context": ["claude_overview", "openai_page", "modelsdev", "openrouter"],
    "max_output": ["claude_overview", "openai_page", "modelsdev"],
    "effort_values": ["openai_page", "claude_effort", "modelsdev"],
    "effort_default": ["claude_overview", "openai_page", "claude_effort"],
    "effort_rejects": ["openai_page"],
    "name": ["claude_overview", "openai_index", "modelsdev", "openrouter"],
    "vendor": ["claude_overview", "openai_index", "modelsdev", "openrouter"],
    "reasoning": ["claude_overview", "openai_page", "modelsdev", "openrouter"],
}
COMPARE = ("price_in", "price_out", "context", "effort_values", "effort_default")


def merge(parts, now):
    """parts: {source: {key: record}} -> (models, conflicts)."""
    keys = set()
    for recs in parts.values():
        keys.update(recs)
    models, conflicts = {}, []
    for key in sorted(keys):
        have = {s: parts[s][key] for s in parts if key in parts[s]}
        rec = {"key": key, "sources": sorted(have)}
        fields = set()
        for r in have.values():
            fields.update(r)
        for f in fields:
            order = PRIORITY.get(f) or list(have)
            vals = [(s, have[s][f]) for s in order + [s for s in have if s not in order]
                    if s in have and have[s].get(f) is not None]
            if f.startswith("price_") and any(v > 0 for _, v in vals):
                vals = [(s, v) for s, v in vals if v > 0]
            if not vals:
                continue
            rec[f] = vals[0][1]
            if f in COMPARE and len({json.dumps(float(v) if isinstance(v, (int, float)) else v, sort_keys=True) for _, v in vals}) > 1:
                conflicts.append({"model": key, "field": f, "values": {s: v for s, v in vals}, "used": vals[0][0]})
        for f in ("providers", "status_doc"):
            if f in fields:
                rec[f] = next(have[s][f] for s in have if f in have[s])
        if rec.get("effort_values") is None and rec.get("or_effort"):
            rec["effort_values_note"] = "OpenRouter reports reasoning_effort support but no value list"
        rec.pop("or_effort", None)
        rec.setdefault("id", strip_vendor(key))
        rec.setdefault("vendor", key.split("/")[0] if "/" in key else "unknown")
        models[key] = rec
    return models, conflicts


STATUS_LATEST_DAYS = 120


def finalize(models, curated, now):
    """Add derived status and tier to every model."""
    for key, m in models.items():
        c = curated.get(key, {})
        if "tier" in c:
            m["tier"], m["tier_basis"] = c["tier"], "curated"
        else:
            m["tier"], m["tier_basis"] = derive_tier(m)
        if m.get("status_doc"):
            m["status"] = m["status_doc"]
        else:
            r = parse_iso(m.get("released"))
            m["status"] = "latest" if r and (now - r).days <= STATUS_LATEST_DAYS else "listed"
        if c.get("notes"):
            m["notes"] = c["notes"]
        m.pop("status_doc", None)
    return models


FAMILY_TIER = [  # (regex on lowercase id, tier) first match wins; curated knowledge of known families
    (r"claude-(fable|mythos)", "top"), (r"claude-opus", "reasoning"), (r"claude-sonnet", "writing"),
    (r"claude-haiku", "bulk"),
    (r"gpt-\d[\d\-]*-astra", "reasoning"), (r"gpt-\d[\d\-]*-sol", "writing"), (r"gpt-\d[\d\-]*-terra", "routine"),
    (r"gpt-\d[\d\-]*-luna", "bulk"), (r"gpt-\d[\d\-]*-(mini|nano)", "bulk"), (r"gpt-oss-120b", "writing"),
    (r"gpt-oss-20b", "bulk"), (r"gpt-\d[\d\-]*-pro$", "top"),
]
NAME_UP = re.compile(r"(opus|ultra|\bmax\b|large|thinking|reasoner|reasoning|best|\bpro\b|fable|astra|405b|supreme|flagship)")
NAME_DOWN = re.compile(r"(haiku|nano|\bmini\b|lite|small|tiny|instant|luna|\bfast\b|cheap|\bflash\b|\b8b\b|\b7b\b|\b3b\b|\b1b\b|distill)")


def band_from_price(out_price):
    if out_price is None:
        return None
    if out_price <= 1.0:
        return "bulk"
    if out_price <= 6.0:
        return "routine"
    if out_price <= 12.0:
        return "writing"
    if out_price <= 25.0:
        return "reasoning"
    return "top"


def derive_tier(m):
    """Return (tier, basis). Order: known family, price band, name tokens, default."""
    mid = (m.get("id") or "").lower()
    for rx, tier in FAMILY_TIER:
        if re.search(rx, norm_id(mid)):
            return tier, "family"
    band = band_from_price(m.get("price_out"))
    if band:
        return band, "price"
    s = (mid + " " + (m.get("name") or "")).lower()
    if NAME_DOWN.search(s):
        return "bulk", "name"
    if NAME_UP.search(s):
        return "reasoning", "name"
    return "writing", "default"


def validate_registry(reg):
    errs = []
    ms = reg.get("models") or {}
    if len(ms) < 20:
        errs.append("too few models (%d)" % len(ms))
    vendors = {m.get("vendor") for m in ms.values()}
    for v in ("anthropic", "openai"):
        if v not in vendors:
            errs.append("no %s models" % v)
    with_eff = [m for m in ms.values() if m.get("effort_values")]
    if len(with_eff) < 5:
        errs.append("fewer than 5 models with effort values")
    for m in ms.values():
        for e in m.get("effort_values") or []:
            if e not in EFFORT_ORDER:
                errs.append("bad effort value %r on %s" % (e, m.get("key")))
    return errs


def load_registry():
    """Runtime copy if it is at least as new as the shipped seed, else the seed."""
    seed = load_json(SEED)
    rt = load_json(home_dir() / "model-registry.json")
    cands = [r for r in (rt, seed) if isinstance(r, dict) and r.get("models")]
    if not cands:
        return None, "none"
    best = max(cands, key=lambda r: parse_iso(r.get("last_refreshed_at") or r.get("created_at")) or dt.datetime.min.replace(tzinfo=dt.timezone.utc))
    return best, ("runtime" if best is rt else "seed")


def freshness(reg, now):
    created = parse_iso(reg.get("created_at")) or now
    months = int(reg.get("refresh_period_months") or PERIOD_MONTHS)
    start, nxt = period_bounds(created, now, months)
    last = parse_iso(reg.get("last_refreshed_at"))
    due = last is None or last < start
    return {"created_at": iso(created), "last_refreshed_at": reg.get("last_refreshed_at"),
            "period_start": iso(start), "next_boundary": iso(nxt), "due": due,
            "days_since_refresh": None if last is None else (now - last).days}


# ----------------------------------------------------------------------------- refresh


def fetch_all(now, only=None, timeout=40):
    parts, meta = {}, {}
    cur_log = {}

    def run(name, fn):
        if only and name not in only:
            return
        t0 = time.time()
        try:
            recs, extra = fn()
            parts[name] = recs
            meta[name] = {"status": "ok", "records": len(recs), "seconds": round(time.time() - t0, 1)}
            meta[name].update(extra or {})
        except Exception as e:  # noqa: BLE001  one bad source must never stop the others
            meta[name] = {"status": "failed", "error": (type(e).__name__ + ": " + str(e))[:160]}

    def mk(url, parser, as_json=False):
        def go():
            body = http_get(url, timeout)
            txt = body.decode("utf-8", "replace")
            data = json.loads(txt) if as_json else txt
            return parser(data), {"url": url, "sha256": hashlib.sha256(body).hexdigest()[:16], "bytes": len(body)}
        return go

    run("modelsdev", mk(SOURCES["modelsdev"], lambda d: parse_modelsdev(d, now), True))
    run("openrouter", mk(SOURCES["openrouter"], lambda d: parse_openrouter(d, now), True))
    run("claude_overview", mk(SOURCES["claude_overview"], parse_claude_overview))
    run("claude_effort", mk(SOURCES["claude_effort"], parse_claude_effort))

    def openai():
        body = http_get(SOURCES["openai_index"], timeout)
        idx, rec_id = parse_openai_index(body.decode("utf-8", "replace"))
        pages = {}
        feat = [k for k, v in idx.items() if v.get("status_doc") == "latest"][:8]
        for k in feat:
            try:
                pg = parse_openai_page(http_get(OPENAI_PAGE.format(idx[k]["id"]), timeout).decode("utf-8", "replace"))
                pg["id"] = idx[k]["id"]
                pages[k] = pg
            except FetchError:
                continue
        parts["openai_page"] = pages
        meta["openai_page"] = {"status": "ok", "records": len(pages)}
        meta["_openai_recommended"] = rec_id
        return idx, {"url": SOURCES["openai_index"], "sha256": hashlib.sha256(body).hexdigest()[:16]}

    run("openai_index", openai)
    if "arena" in (only or ["arena"]):
        try:
            http_get(SOURCES["arena"], 15)
            meta["arena"] = {"status": "reachable-not-parsed", "note": "use import-arena with a snapshot file"}
        except FetchError as e:
            meta["arena"] = {"status": "blocked", "error": str(e), "note": "scripted access is refused; import a snapshot file instead (import-arena). Not bypassed."}
    return parts, meta


def refresh(target="runtime", only=None, reason="manual", now=None, quiet=False):
    now = now or now_utc()
    base, where = load_registry()
    if base is None:
        base = load_json(SEED)  # bootstrap seed may hold only created_at, curated notes and arena data
    reg = json.loads(json.dumps(base)) if base else empty_registry(now)
    parts, meta = fetch_all(now, only)
    ok = [s for s in parts if parts[s]]
    if not ok:
        return False, {"error": "no source could be read", "sources": meta}
    models, conflicts = merge(parts, now)
    # keep previous records for models no longer returned by any source (marks them stale)
    old = reg.get("models") or {}
    stale = 0
    if only:  # partial refresh: keep everything we did not re-read
        for k, v in old.items():
            if k not in models:
                models[k] = v
    else:
        for k, v in old.items():
            if k not in models and (v.get("status") == "latest"):
                v = dict(v)
                v["stale_since"] = v.get("stale_since") or iso(now)
                models[k] = v
                stale += 1
    models = finalize(models, reg.get("curated") or {}, now)
    new = dict(reg)
    new.update({"models": models, "conflicts": conflicts[:200], "tool_version": VERSION,
                "last_refreshed_at": iso(now)})
    new["sources"] = {s: dict(meta.get(s, {}), fetched_at=iso(now)) if s in meta else reg.get("sources", {}).get(s)
                      for s in set(list(meta) + list(reg.get("sources", {}))) if not s.startswith("_")}
    if meta.get("_openai_recommended"):
        new["recommended"] = dict(new.get("recommended") or {}, openai=meta["_openai_recommended"])
    log = (reg.get("refresh_log") or [])[-4:]
    log.append({"at": iso(now), "reason": reason, "ok": sorted(parts), "failed": sorted(s for s, m in meta.items() if not s.startswith("_") and m.get("status") not in ("ok",))})
    new["refresh_log"] = log
    errs = validate_registry(new)
    if errs:
        return False, {"error": "validation failed, registry unchanged", "problems": errs, "sources": meta}
    path = SEED if target == "seed" else home_dir() / "model-registry.json"
    if path.exists() and path != SEED:
        try:
            atomic_write(path.with_suffix(".json.bak"), path.read_text(encoding="utf-8"))
        except OSError:
            pass
    atomic_write(path, json.dumps(new, indent=1, sort_keys=True) + "\n")
    st = load_json(home_dir() / "router-state.json", {})
    st.update({"installed_tool_version": VERSION, "last_refresh_at": iso(now), "last_error": None, "last_attempt_at": iso(now)})
    atomic_write(home_dir() / "router-state.json", json.dumps(st, indent=1) + "\n")
    return True, {"written": str(path), "models": len(models), "stale_kept": stale,
                  "conflicts": len(conflicts), "sources": meta}


def ensure_fresh(background=False, force=False, quiet=True):
    now = now_utc()
    reg, where = load_registry()
    st = load_json(home_dir() / "router-state.json", {})
    new_install = (home_dir() / "model-registry.json").exists() is False or st.get("installed_tool_version") != VERSION
    fr = freshness(reg, now) if reg else {"due": True}
    reason = "new-install" if new_install else ("due" if fr["due"] else None)
    if force:
        reason = reason or "forced"
    if not reason:
        return {"action": "none", "reason": "registry current", "freshness": fr}
    last_try = parse_iso(st.get("last_attempt_at"))
    if not force and st.get("last_error") and last_try and (now - last_try).total_seconds() < RETRY_AFTER_HOURS * 3600:
        return {"action": "skipped", "reason": "recent failed attempt; retrying after %dh" % RETRY_AFTER_HOURS, "freshness": fr}
    lock = home_dir() / "refresh.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime < 600:
        return {"action": "skipped", "reason": "refresh already running"}
    if background:
        home_dir().mkdir(parents=True, exist_ok=True)
        lock.write_text(str(os.getpid()))
        cmd = [sys.executable, str(SCRIPT), "refresh", "--reason", reason, "--release-lock"]
        kw = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
        if os.name == "nt":
            kw["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
        else:
            kw["start_new_session"] = True
        subprocess.Popen(cmd, **kw)
        return {"action": "started-background", "reason": reason}
    ok, info = refresh(reason=reason, now=now)
    if not ok:
        st["last_error"] = info.get("error")
        st["last_attempt_at"] = iso(now)
        atomic_write(home_dir() / "router-state.json", json.dumps(st, indent=1) + "\n")
    return {"action": "refreshed" if ok else "failed", "reason": reason, "info": info}


# ----------------------------------------------------------------------------- detection

CREDENTIAL_FILES = {"auth.json", ".env", "credentials.json", "mcp-tokens"}


def read_text_safe(p, limit=400_000):
    if Path(p).name in CREDENTIAL_FILES:
        return ""
    try:
        return Path(p).read_text(encoding="utf-8", errors="ignore")[:limit]
    except OSError:
        return ""


def toml_values(text):
    """Tiny TOML reader for top-level and [section] string keys (enough for model settings)."""
    try:
        import tomllib  # Python 3.11+
        return tomllib.loads(text)
    except Exception:  # noqa: BLE001
        pass
    out, cur = {}, None
    cur = out
    for ln in text.splitlines():
        ln = ln.split("#", 1)[0].strip() if not re.search(r'=\s*"[^"]*#', ln) else ln.strip()
        m = re.match(r"^\[([^\]]+)\]$", ln)
        if m:
            cur = out
            for part in m.group(1).replace('"', "").split("."):
                cur = cur.setdefault(part, {})
            continue
        m = re.match(r'^([\w\-]+)\s*=\s*"([^"]*)"$', ln)
        if m:
            cur[m.group(1)] = m.group(2)
    return out


def yaml_block(text, key):
    """Direct scalar children of a top-level YAML mapping key. Minimal on purpose."""
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if re.match(r"^%s\s*:\s*$" % re.escape(key), ln):
            kids, ind = {}, None
            for ln2 in lines[i + 1:]:
                if not ln2.strip() or ln2.lstrip().startswith("#"):
                    continue
                cur = len(ln2) - len(ln2.lstrip())
                if cur == 0:
                    break
                ind = cur if ind is None else ind
                if cur == ind:
                    m = re.match(r"^\s*([\w\-]+)\s*:\s*(.*?)\s*$", ln2)
                    if m and m.group(2) and not re.search(r"(key|token|secret|password)", m.group(1), re.I):
                        kids[m.group(1)] = m.group(2).strip("'\"")
            return kids
    return {}


def detect(probe=False, extra_models=None):
    env = os.environ
    found = {"harnesses": [], "configured": [], "available": [], "providers_with_keys": [], "gateways": [], "notes": []}
    home = Path.home()

    def add_cfg(h, model, effort, src, **kw):
        if model:
            d = {"harness": h, "model": model, "effort": effort, "source": src}
            d.update(kw)
            found["configured"].append(d)

    # Claude Code
    cc = home / ".claude"
    if env.get("CLAUDECODE") or env.get("CLAUDE_CODE_ENTRYPOINT") or cc.exists():
        found["harnesses"].append({"name": "claude-code", "running": bool(env.get("CLAUDECODE"))})
        for p in (cc / "settings.json", Path.cwd() / ".claude" / "settings.json", Path.cwd() / ".claude" / "settings.local.json"):
            d = load_json(p, {}) if p.exists() else {}
            if isinstance(d, dict):
                add_cfg("claude-code", d.get("model"), d.get("effortLevel") or d.get("effort"), str(p))
        for k in ("ANTHROPIC_MODEL", "ANTHROPIC_DEFAULT_OPUS_MODEL", "ANTHROPIC_DEFAULT_SONNET_MODEL",
                  "ANTHROPIC_DEFAULT_HAIKU_MODEL", "CLAUDE_CODE_SUBAGENT_MODEL"):
            add_cfg("claude-code", env.get(k), env.get("CLAUDE_CODE_EFFORT_LEVEL"), "env:" + k)
    # Codex
    ch = Path(env.get("CODEX_HOME") or home / ".codex")
    if ch.exists() or env.get("CODEX_HOME"):
        found["harnesses"].append({"name": "codex", "running": bool(env.get("CODEX_SANDBOX") or env.get("CODEX_HOME"))})
        cfg = toml_values(read_text_safe(ch / "config.toml"))
        add_cfg("codex", cfg.get("model"), cfg.get("model_reasoning_effort"), str(ch / "config.toml"))
        for name, prof in (cfg.get("profiles") or {}).items():
            if isinstance(prof, dict):
                add_cfg("codex", prof.get("model"), prof.get("model_reasoning_effort"), str(ch / "config.toml") + "#" + name, profile=name)
        for name, prov in (cfg.get("model_providers") or {}).items():
            if isinstance(prov, dict) and prov.get("base_url"):
                found["gateways"].append({"name": name, "base_url": prov["base_url"], "harness": "codex"})
    # Hermes
    hh = None
    for c in (env.get("HERMES_HOME"), str(Path(env.get("LOCALAPPDATA", "")) / "hermes") if env.get("LOCALAPPDATA") else None,
              str(home / ".hermes"), str(home / ".config" / "hermes")):
        if c and (Path(c) / "config.yaml").exists():
            hh = Path(c)
            break
    if hh:
        found["harnesses"].append({"name": "hermes", "running": bool(env.get("HERMES_HOME")), "home": str(hh)})
        cfgs = [("default", hh / "config.yaml")] + [(p.name, p / "config.yaml") for p in sorted((hh / "profiles").glob("*")) if (p / "config.yaml").exists()]
        for prof, f in cfgs:
            blk = yaml_block(read_text_safe(f), "model")
            add_cfg("hermes", blk.get("default"), None, str(f), profile=prof, provider=blk.get("provider"))
            if blk.get("base_url"):
                found["gateways"].append({"name": blk.get("provider") or prof, "base_url": blk["base_url"], "harness": "hermes"})
        pm = load_json(hh / "provider_models_cache.json", {})
        for prov, v in (pm.items() if isinstance(pm, dict) else []):
            for mid in (v.get("models") or []) if isinstance(v, dict) else []:
                found["available"].append({"model": mid, "provider": prov.split(":")[0], "how": "hermes provider cache", "harness": "hermes"})
    # OpenCode
    oc = home / ".config" / "opencode"
    for f in (oc / "opencode.json", oc / "opencode.jsonc"):
        if f.exists():
            found["harnesses"].append({"name": "opencode", "running": False})
            d = load_json(f, {}) if f.suffix == ".json" else {}
            add_cfg("opencode", (d.get("model") or "").split("/")[-1] or None, None, str(f))
            break
    # Keys (names only)
    for k, (prov, _, _) in PROVIDER_KEYS.items():
        if env.get(k):
            found["providers_with_keys"].append({"provider": prov, "env": k})
    # Probing is opt-in
    if probe:
        for k, (prov, url, style) in PROVIDER_KEYS.items():
            key = env.get(k)
            if not key:
                continue
            hdr = {"x-api-key": key, "anthropic-version": "2023-06-01"} if style == "anthropic" else {"Authorization": "Bearer " + key}
            try:
                data = json.loads(http_get(url, 20, hdr).decode("utf-8", "replace"))
                ids = [m.get("id") for m in (data.get("data") or data.get("models") or []) if isinstance(m, dict)]
                for mid in ids:
                    if mid:
                        found["available"].append({"model": str(mid).replace("models/", ""), "provider": prov, "how": "api probe"})
            except (FetchError, ValueError) as e:
                found["notes"].append("probe %s failed: %s" % (prov, str(e)[:80]))
        seen = set()
        for g in list(found["gateways"]) + [{"name": "ollama", "base_url": "http://localhost:11434/v1"},
                                           {"name": "lmstudio", "base_url": "http://localhost:1234/v1"}]:
            u = g["base_url"].rstrip("/")
            if u in seen or not host_ok(u + "/models", allow_local=True) or not any(h in u for h in LOCAL_HOSTS):
                continue
            seen.add(u)
            try:
                data = json.loads(http_get(u + "/models", 5, allow_local=True).decode("utf-8", "replace"))
                for m in data.get("data", []):
                    if m.get("id"):
                        found["available"].append({"model": m["id"], "provider": "local:" + g["name"], "how": "local gateway probe"})
            except (FetchError, ValueError):
                continue
    for mid in extra_models or []:
        found["available"].append({"model": mid, "provider": "user", "how": "--models"})
    return found


# ----------------------------------------------------------------------------- routing


def load_matrix():
    return load_json(MATRIX, {}) or {}


def find_model(reg, ident):
    """Look up a registry record by id, alias or normalised key."""
    if not ident:
        return None
    ms = reg["models"]
    n = norm_id(ident)
    ALIAS = {"opus": "claude-opus", "sonnet": "claude-sonnet", "haiku": "claude-haiku", "fable": "claude-fable"}
    for key, m in ms.items():
        if n in (key, strip_vendor(key), norm_id(m.get("id"))):
            return m
    if n in ALIAS:
        cands = [m for k, m in ms.items() if strip_vendor(k).startswith(ALIAS[n]) and m.get("vendor") == "anthropic"]
        cands.sort(key=lambda m: m.get("released") or "", reverse=True)
        return cands[0] if cands else None
    for key, m in ms.items():
        if strip_vendor(key).startswith(n + "-") and len(n) > 8:
            return m
    return None


EFFORT_SUFFIX = re.compile(r"-(?:thinking-)?(none|minimal|low|medium|high|xhigh|max)$")


def resolve_gateway_id(reg, gid):
    """Map a gateway or provider-prefixed id to (registry model or None, effort baked into the name or None).
    'agy/claude-opus-5-5-high' -> (claude-opus-5-5, 'high'); 'openai/gpt-6.2-sol' -> (gpt-6.2-sol, None)."""
    direct = find_model(reg, gid)
    if direct and "/" not in gid:
        return direct, None
    base = gid.lower().rsplit("/", 1)[-1]
    variant = None
    m = EFFORT_SUFFIX.search(base)
    if m:
        variant, base = m.group(1), base[:m.start()]
    base = re.sub(r"-thinking$", "", base)
    found = find_model(reg, base) if len(base) > 4 else None
    if found and norm_id(found.get("id")) != norm_id(base):
        found = None  # no fuzzy prefix matches for gateway ids
    return (found, variant if found else None) if found else (direct, None)


def synth_model(ident):
    """Unknown model: infer tier from the name only (low confidence)."""
    m = {"id": ident, "key": norm_id(ident), "vendor": "unknown", "name": ident, "effort_values": None}
    m["tier"], m["tier_basis"] = derive_tier(m)
    m["status"] = "unknown-to-registry"
    return m


def clamp_effort(model, want):
    """Closest supported effort at or below `want` (cheaper first), else lowest above it."""
    if not model.get("reasoning", True) and model.get("effort_values") in (None, []) and model.get("reasoning") is False:
        return None, "model does not reason; effort not applicable"
    vals = model.get("effort_values")
    if not vals:
        return want, "effort values for this model are not in the registry; sent as requested, unverified"
    rej = set(model.get("effort_rejects") or [])
    vals = [v for v in vals if v not in rej]
    if want in vals:
        return want, None
    w = EFFORT_ORDER.index(want)
    below = [v for v in vals if EFFORT_ORDER.index(v) <= w]
    if below:
        pick = max(below, key=EFFORT_ORDER.index)
    else:
        pick = min(vals, key=EFFORT_ORDER.index)
    return pick, "%s not supported by this model; using %s" % (want, pick)


def outcome_adjust(agent, policy_tier, policy_effort, floor_effort, max_tier, outcomes):
    """Replay gate results: two fails in a row step up, two clean passes in a row step down."""
    tier_i, eff_i = TIER_ORDER.index(policy_tier), EFFORT_ORDER.index(policy_effort)
    t0, floor_i, cap_t = tier_i, EFFORT_ORDER.index(floor_effort), TIER_ORDER.index(max_tier)
    streak, last, steps = 0, None, []
    for o in outcomes:
        if o.get("agent") != agent:
            continue
        res = "pass" if (o.get("result") == "pass" and not o.get("fix_list")) else ("fail" if o.get("result") == "fail" else "pass-with-fixes")
        if res == "pass-with-fixes":
            streak, last = 0, None
            continue
        streak = streak + 1 if res == last else 1
        last = res
        if streak >= 2:
            if res == "fail":
                if eff_i < EFFORT_ORDER.index("xhigh"):
                    eff_i += 1
                    steps.append("effort up to " + EFFORT_ORDER[eff_i])
                elif tier_i < cap_t:
                    tier_i += 1
                    eff_i = max(EFFORT_ORDER.index("high"), floor_i)
                    steps.append("tier up to " + TIER_ORDER[tier_i])
            else:
                if eff_i > floor_i:
                    eff_i -= 1
                    steps.append("effort down to " + EFFORT_ORDER[eff_i])
                elif tier_i > t0:
                    tier_i -= 1
                    steps.append("tier down to " + TIER_ORDER[tier_i])
            streak, last = 0, None
    return TIER_ORDER[tier_i], EFFORT_ORDER[eff_i], steps


def read_outcomes(path=None):
    path = path or home_dir() / "outcomes.jsonl"
    out = []
    try:
        for ln in Path(path).read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(ln))
            except ValueError:
                continue
    except OSError:
        pass
    return out


def tier_neighbours(tier):
    i = TIER_ORDER.index(tier)
    order = [tier] + [TIER_ORDER[j] for j in range(i + 1, len(TIER_ORDER))] + [TIER_ORDER[j] for j in range(i - 1, -1, -1)]
    return order


def arena_score(reg, m):
    a = (reg.get("arena") or {}).get("agent") or []
    nm = norm_id(m.get("name") or m.get("id"))
    best = None
    for row in a:
        if norm_id(re.sub(r"\(.*?\)", "", row.get("model", ""))) == nm and (best is None or row.get("score", 0) > best):
            best = row.get("score")
    return best


def route(reg, agent=None, tier=None, effort=None, vendor="auto", models=None, harness=None,
          probe=False, max_ok=False, outcomes=None, task_note=None):
    matrix = load_matrix()
    asg = (matrix.get("assignments") or {}).get(agent or "", {}) if agent else {}
    if not asg and not tier:
        raise SystemExit("unknown agent %r: pass --tier or use one of: %s" % (agent, ", ".join(sorted((matrix.get('assignments') or {})))))
    p_tier = tier or asg.get("tier") or "writing"
    p_eff = effort or asg.get("effort") or "medium"
    floor = "high" if p_tier in ("reasoning", "top") and agent in ("qa-red-team", "sales-strategist", "gtm-strategist", "manager-plan-and-gates") else "low"
    cap_tier = asg.get("escalate_tier") or p_tier
    reasons = []
    t, e, steps = outcome_adjust(agent, p_tier, p_eff, floor, cap_tier if TIER_ORDER.index(cap_tier) >= TIER_ORDER.index(p_tier) else p_tier,
                                 outcomes if outcomes is not None else read_outcomes())
    if steps:
        reasons.append("adjusted from gate results: " + "; ".join(steps))
    if e == "max" and not max_ok:
        e = "xhigh"
        reasons.append("max is never a default; pass --allow-max for a one-off decision-grade task")
    env = detect(probe=probe, extra_models=models)
    if models:  # an explicit list overrides whatever the harness reports
        env["available"] = [a for a in env["available"] if a["how"] == "--models"]
    hname = harness or (env["harnesses"][0]["name"] if env["harnesses"] else "generic")
    cands = []
    avail = [a for a in env["available"] if a.get("harness") in (None, hname)]
    if avail:
        seen = set()
        for a in avail:
            m, variant = resolve_gateway_id(reg, a["model"])
            m = m or synth_model(a["model"])
            sig = (m["key"], variant, a["provider"])
            if sig in seen:
                continue
            seen.add(sig)
            cands.append(dict(m, _how=a["how"], _provider=a["provider"], _via=a["model"], _variant=variant))
        basis = "detected or given availability"
    else:
        # assume the harness's own vendor line is reachable (subscription or default provider)
        want_vendor = {"claude-code": "anthropic", "codex": "openai"}.get(hname)
        for m in reg["models"].values():
            if m.get("status") in ("latest",) and (not want_vendor or m.get("vendor") == want_vendor) and m.get("tool_call", True):
                cands.append(dict(m, _how="assumed (registry latest)", _provider=want_vendor or m.get("vendor"),
                                  _via=m.get("id"), _variant=None))
        basis = "assumed from registry (nothing detected; use --probe or --models to verify)"
    if vendor != "auto":
        cands = [c for c in cands if vendor in (c.get("vendor"), c.get("_provider"))]
    cfg = [c for c in env["configured"] if c["harness"] == hname]
    cfg_ids = {norm_id(c["model"]) for c in cfg}

    def rank(c):
        sc = arena_score(reg, c)
        known = c.get("status") != "unknown-to-registry"
        configured = c["key"] in cfg_ids or norm_id(c.get("id")) in cfg_ids or norm_id(c.get("_via")) in cfg_ids
        return (known, sc or 0, c.get("status") == "latest", c.get("released") or "", configured)

    choice, used_tier = None, None
    for tt in tier_neighbours(t):
        pool = [c for c in cands if c.get("tier") == tt]
        if pool:
            curated_id = ((matrix.get("vendors") or {}).get("anthropic" if vendor in ("anthropic",) else vendor, {}).get("models", {}).get(tt, {}) or {}).get("id") if vendor not in ("auto",) else None
            pool.sort(key=rank, reverse=True)
            if curated_id:
                pool.sort(key=lambda c: norm_id(c.get("id")) != norm_id(curated_id))
            choice, used_tier = pool[0], tt
            if tt != t:
                reasons.append("no available model in tier %s; used %s" % (t, tt))
            fallbacks = [c for c in cands if c is not choice and c.get("tier") in tier_neighbours(t)[:3]]
            fallbacks.sort(key=rank, reverse=True)
            break
    if not choice:
        return {"ok": False, "error": "no candidate model available", "harness": hname, "basis": basis}
    eff, note = clamp_effort(choice, e)
    wire_model, effort_mode = choice.get("id"), "parameter"
    same = [c for c in cands if c["key"] == choice["key"] and c["_provider"] == choice["_provider"]]
    if any(c.get("_variant") for c in same):  # gateway encodes effort in the model name
        names = {c["_variant"]: c for c in same if c.get("_variant")}
        want = eff or e
        pick = names.get(want)
        if not pick:
            order = sorted(names, key=lambda v: abs(EFFORT_ORDER.index(v) - EFFORT_ORDER.index(want)))
            pick = names[order[0]]
            reasons.append("gateway offers effort variants %s; nearest to %s is %s" % (sorted(names, key=EFFORT_ORDER.index), want, pick["_variant"]))
        choice, wire_model, effort_mode, eff = pick, pick["_via"], "in-model-name", pick["_variant"]
    elif choice.get("_via") and choice["_via"] != choice.get("id"):
        wire_model = choice["_via"]
    if note:
        reasons.append(note)
    if choice.get("_how", "").startswith("assumed"):
        reasons.append("availability assumed, not verified")
    if choice.get("tier_basis") in ("name", "default"):
        reasons.append("tier of this model inferred from its name only (low confidence)")
    def brief(c):
        return {"model": c.get("_via") or c.get("id"), "vendor": c.get("vendor"), "provider": c.get("_provider"), "tier": c.get("tier")}
    return {"ok": True, "agent": agent, "harness": hname, "policy": {"tier": p_tier, "effort": p_eff},
            "tier": used_tier, "model": wire_model, "registry_model": choice.get("id"), "provider": choice.get("_provider"),
            "vendor": choice.get("vendor"), "effort": eff, "effort_mode": effort_mode, "effort_supported": choice.get("effort_values"),
            "price_per_mtok": {"in": choice.get("price_in"), "out": choice.get("price_out")},
            "arena_agent_score": arena_score(reg, choice), "basis": basis, "reasons": reasons,
            "fallbacks": [brief(c) for c in fallbacks[:4]], "task_note": task_note}


# ----------------------------------------------------------------------------- CLI


def out(obj, fmt="json"):
    if fmt == "json":
        print(json.dumps(obj, indent=2, sort_keys=False, ensure_ascii=False))
    else:
        if isinstance(obj, dict) and obj.get("ok") and "model" in obj:
            print("%s on %s (effort %s) via %s" % (obj["agent"] or obj["tier"], obj["model"], obj["effort"], obj["harness"]))
            for r in obj["reasons"]:
                print("  - " + r)
        else:
            print(json.dumps(obj, indent=2, ensure_ascii=False))


def cmd_status(a):
    reg, where = load_registry()
    if not reg:
        out({"ok": False, "error": "no registry found"})
        return 1
    fr = freshness(reg, now_utc())
    st = load_json(home_dir() / "router-state.json", {})
    out({"registry": where, "models": len(reg["models"]), "freshness": fr, "tool_version": VERSION,
         "sources": {k: v.get("status") for k, v in (reg.get("sources") or {}).items() if isinstance(v, dict)},
         "last_error": st.get("last_error"), "home": str(home_dir())})
    return 0


def cmd_refresh(a):
    lock = home_dir() / "refresh.lock"
    try:
        ok, info = refresh(target=a.target, only=a.only.split(",") if a.only else None, reason=a.reason)
        if not ok:
            st = load_json(home_dir() / "router-state.json", {})
            st.update({"last_error": info.get("error"), "last_attempt_at": iso(now_utc())})
            atomic_write(home_dir() / "router-state.json", json.dumps(st, indent=1) + "\n")
        if not a.quiet:
            out(dict(info, ok=ok))
        return 0 if ok else 2
    finally:
        if a.release_lock and lock.exists():
            try:
                lock.unlink()
            except OSError:
                pass


def cmd_ensure(a):
    res = ensure_fresh(background=a.background, force=a.force)
    if not a.quiet or res["action"] in ("failed",):
        out(res)
    return 0


def cmd_detect(a):
    out(detect(probe=a.probe, extra_models=a.models.split(",") if a.models else None))
    return 0


def cmd_models(a):
    reg, _ = load_registry()
    rows = []
    for m in reg["models"].values():
        if a.vendor and m.get("vendor") != a.vendor:
            continue
        if a.tier and m.get("tier") != a.tier:
            continue
        if a.latest and m.get("status") != "latest":
            continue
        rows.append({"id": m.get("id"), "vendor": m.get("vendor"), "tier": m.get("tier"), "status": m.get("status"),
                     "effort": m.get("effort_values"), "default": m.get("effort_default"),
                     "price": [m.get("price_in"), m.get("price_out")], "released": m.get("released")})
    rows.sort(key=lambda r: (r["vendor"] or "", r["released"] or ""), reverse=False)
    out(rows[: a.limit])
    return 0


def cmd_route(a):
    reg, _ = load_registry()
    if not reg:
        out({"ok": False, "error": "no registry; run refresh"})
        return 1
    res = route(reg, agent=a.agent, tier=a.tier, effort=a.effort, vendor=a.vendor,
                models=a.models.split(",") if a.models else None, harness=a.harness,
                probe=a.probe, max_ok=a.allow_max)
    out(res, a.format)
    return 0 if res.get("ok") else 1


def cmd_feedback(a):
    rec = {"ts": iso(now_utc()), "agent": a.agent, "model": a.model, "effort": a.effort,
           "result": a.result, "fix_list": bool(a.fix_list), "gate": a.gate}
    p = Path(a.file) if a.file else home_dir() / "outcomes.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(rec) + "\n")
    out({"ok": True, "recorded": rec, "file": str(p)})
    return 0


def cmd_import_arena(a):
    snap = load_json(a.file)
    if not isinstance(snap, dict) or not isinstance(snap.get("boards"), dict):
        out({"ok": False, "error": "expected {'snapshot': 'YYYY-MM-DD', 'source': ..., 'boards': {'agent': [{'model','score','rank'}]}}"})
        return 1
    reg, where = load_registry()
    reg = json.loads(json.dumps(reg))
    reg["arena"] = {"snapshot": snap.get("snapshot"), "source": snap.get("source", "manual import"),
                    "imported_at": iso(now_utc()), **snap["boards"]}
    path = SEED if a.target == "seed" else home_dir() / "model-registry.json"
    atomic_write(path, json.dumps(reg, indent=1, sort_keys=True) + "\n")
    out({"ok": True, "written": str(path), "boards": list(snap["boards"])})
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="gtm_model_router", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    r = sub.add_parser("refresh")
    r.add_argument("--target", choices=["runtime", "seed"], default="runtime", help="seed rewrites the shipped file (maintainers)")
    r.add_argument("--only", help="comma list of sources to re-read")
    r.add_argument("--reason", default="manual")
    r.add_argument("--quiet", action="store_true")
    r.add_argument("--release-lock", action="store_true", help=argparse.SUPPRESS)
    r.set_defaults(fn=cmd_refresh)
    e = sub.add_parser("ensure-fresh")
    e.add_argument("--background", action="store_true")
    e.add_argument("--force", action="store_true")
    e.add_argument("--quiet", action="store_true")
    e.set_defaults(fn=cmd_ensure)
    d = sub.add_parser("detect")
    d.add_argument("--probe", action="store_true", help="call provider and local gateway model lists (uses keys from the environment)")
    d.add_argument("--models", help="comma list of model ids you know are available")
    d.set_defaults(fn=cmd_detect)
    m = sub.add_parser("models")
    m.add_argument("--vendor")
    m.add_argument("--tier", choices=TIER_ORDER)
    m.add_argument("--latest", action="store_true")
    m.add_argument("--limit", type=int, default=80)
    m.set_defaults(fn=cmd_models)
    rt = sub.add_parser("route")
    rt.add_argument("--agent", help="agent or work item from model-matrix.json")
    rt.add_argument("--tier", choices=TIER_ORDER)
    rt.add_argument("--effort", choices=[x for x in EFFORT_ORDER if x not in ("none", "minimal")])
    rt.add_argument("--vendor", default="auto", help="anthropic, openai, or auto (any available)")
    rt.add_argument("--models", help="comma list of available model ids (overrides detection)")
    rt.add_argument("--harness")
    rt.add_argument("--probe", action="store_true")
    rt.add_argument("--allow-max", action="store_true")
    rt.add_argument("--format", choices=["json", "text"], default="json")
    rt.set_defaults(fn=cmd_route)
    f = sub.add_parser("feedback")
    f.add_argument("--agent", required=True)
    f.add_argument("--result", choices=["pass", "fail"], required=True)
    f.add_argument("--fix-list", action="store_true", help="the pass still needed fixes")
    f.add_argument("--model")
    f.add_argument("--effort")
    f.add_argument("--gate")
    f.add_argument("--file", help="outcomes file (default: user data dir)")
    f.set_defaults(fn=cmd_feedback)
    ia = sub.add_parser("import-arena")
    ia.add_argument("file")
    ia.add_argument("--target", choices=["runtime", "seed"], default="runtime")
    ia.set_defaults(fn=cmd_import_arena)
    return p


def main(argv=None):
    a = build_parser().parse_args(argv)
    try:
        return a.fn(a)
    except BrokenPipeError:
        return 0


if __name__ == "__main__":
    sys.exit(main())
