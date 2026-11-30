#!/usr/bin/env python3
"""GTM-OS repo linter. Run from the repo root: python3 scripts/validate.py [--strict]

Checks (ERROR fails the run; WARN is reported):
  skills     frontmatter keys, name == folder, description length, required headings
  library    frameworks/templates frontmatter + required headings by kind
  agents     frontmatter (name, description, model)
  paths      every referenced repo path resolves
  json       every *.json parses; schemas are valid 2020-12; schema examples validate
  integrity  personal data patterns, unsourced percentages, banned branding, leftover _sources refs
  size       SKILL.md and reference files <= 400 lines
"""
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("pip install pyyaml jsonschema")
try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
STRICT = "--strict" in sys.argv
errors, warns = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warns.append(msg)


def rel(p):
    return str(Path(p).relative_to(ROOT))


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    try:
        return yaml.safe_load(parts[1]) or {}, parts[2]
    except yaml.YAMLError as e:
        err(f"{rel(path)}: invalid YAML frontmatter: {e}")
        return {}, parts[2]


def headings(body):
    return [h.strip() for h in re.findall(r"^#{2}\s+(.+)$", body, re.M)]


LIBRARY_SKILLS = {"gtm-frameworks", "gtm-templates"}
SKILL_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
SKILL_HEADINGS = ["Use when", "Do not use when", "Inputs", "Modes", "Procedures", "Deliverables",
                  "Quality gate", "Approval gates", "Failure modes", "Handoffs", "References"]
FRAMEWORK_HEADINGS = ["Purpose", "When not to use", "Inputs", "Procedure", "Output schema",
                      "Interpretation rules", "Failure modes", "AI execution prompt"]
TEMPLATE_HEADINGS = ["Purpose", "Fields", "Completion rules", "Blank", "Worked example", "AI fill prompt"]
LIB_KEYS = {"id", "title", "kind", "use_when", "inputs", "outputs", "related", "notion_ids"}


def check_skills():
    names = set()
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        sk = d / "SKILL.md"
        if not sk.exists():
            err(f"skills/{d.name}: missing SKILL.md")
            continue
        fm, body = frontmatter(sk)
        if fm is None:
            err(f"{rel(sk)}: no frontmatter")
            continue
        names.add(d.name)
        extra = set(fm) - SKILL_KEYS
        if extra:
            err(f"{rel(sk)}: non-standard frontmatter keys {sorted(extra)} (put them under metadata)")
        if fm.get("name") != d.name:
            err(f"{rel(sk)}: name '{fm.get('name')}' != folder '{d.name}'")
        desc = fm.get("description") or ""
        if not desc:
            err(f"{rel(sk)}: empty description")
        elif len(desc) > 1024:
            err(f"{rel(sk)}: description {len(desc)} chars > 1024")
        if "<" in desc or ">" in desc:
            warn(f"{rel(sk)}: description contains angle brackets")
        if d.name not in LIBRARY_SKILLS and d.name != "gtm-os":
            hs = headings(body)
            missing = [h for h in SKILL_HEADINGS if not any(x.lower().startswith(h.lower()) for x in hs)]
            if missing:
                err(f"{rel(sk)}: missing headings {missing}")
        n = body.count("\n")
        if n > 400:
            warn(f"{rel(sk)}: {n} lines (> 400)")
    return names


def check_library():
    for lib, kind, req in (("gtm-frameworks", "framework", FRAMEWORK_HEADINGS),
                           ("gtm-templates", "template", TEMPLATE_HEADINGS)):
        for f in sorted((SKILLS / lib / "references").glob("*.md")):
            fm, body = frontmatter(f)
            if fm is None:
                err(f"{rel(f)}: no frontmatter")
                continue
            missing_keys = LIB_KEYS - set(fm)
            if missing_keys:
                err(f"{rel(f)}: missing frontmatter keys {sorted(missing_keys)}")
            if fm.get("id") != f.stem:
                err(f"{rel(f)}: id '{fm.get('id')}' != filename '{f.stem}'")
            if fm.get("kind") != kind:
                err(f"{rel(f)}: kind '{fm.get('kind')}' != '{kind}'")
            hs = headings(body)
            missing = [h for h in req if not any(x.lower().startswith(h.lower()) for x in hs)]
            if missing:
                err(f"{rel(f)}: missing headings {missing}")


def check_agents():
    for f in sorted((ROOT / "agents").glob("*.md")):
        fm, _ = frontmatter(f)
        if not fm:
            err(f"{rel(f)}: no frontmatter")
            continue
        for k in ("name", "description", "model"):
            if k not in fm:
                err(f"{rel(f)}: missing '{k}'")
        if fm.get("name") != f.stem:
            err(f"{rel(f)}: name '{fm.get('name')}' != filename")
        if fm.get("model") not in {"opus", "sonnet", "haiku", "inherit"}:
            err(f"{rel(f)}: model '{fm.get('model')}' not in opus/sonnet/haiku/inherit")
        if fm.get("effort") not in {"low", "medium", "high", "xhigh", "max"}:
            err(f"{rel(f)}: effort '{fm.get('effort')}' not in low/medium/high/xhigh/max (set it explicitly; see model-routing.md section 8)")


PATH_RE = re.compile(r"(?<![\w./-])((?:[a-z0-9-]+/)+[A-Za-z0-9_.<>*{}-]+\.(?:md|json|jsonl|py|js|yaml|yml))")
ROOT_PREFIXES = ("agents/", "profiles/", "evals/", "scripts/", "commands/", "skills/", ".claude-plugin/")


def resolve(ref, src):
    if any(ch in ref for ch in "<>*{}"):
        return True  # pattern, not a concrete path
    candidates = []
    if ref.startswith(ROOT_PREFIXES):
        candidates.append(ROOT / ref)
    candidates += [SKILLS / ref, src.parent / ref, ROOT / ref]
    # paths inside a skill relative to the skill folder (e.g. references/x.md)
    for parent in src.parents:
        if parent.parent == SKILLS:
            candidates.append(parent / ref)
            break
    if any(c.exists() for c in candidates):
        return True
    # generic "references/<file>" meaning "that skill's own file" (e.g. each department's references/audit.md)
    if ref.startswith("references/"):
        return any((d / ref).exists() for d in SKILLS.iterdir() if d.is_dir())
    return False


SKIP_PREFIXES = ("workspace/", "00_", "10_", "20_", "30_", "40_", "50_", "60_", "70_", "90_",
                 "http", "www.", "e.g", "_sources/")


def check_paths():
    for f in ROOT.rglob("*.md"):
        if ".git" in f.parts or "_sources" in f.parts:
            continue
        text = f.read_text(encoding="utf-8")
        for m in PATH_RE.finditer(text):
            ref = m.group(1)
            if ref.startswith(SKIP_PREFIXES) or "/workspace/" in ref and "assets/workspace" not in ref:
                continue
            if not resolve(ref, f):
                (err if STRICT else warn)(f"{rel(f)}: unresolved path '{ref}'")


def check_json():
    for f in ROOT.rglob("*.json"):
        if ".git" in f.parts or "_sources" in f.parts:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err(f"{rel(f)}: invalid JSON: {e}")
            continue
        if f.name.endswith(".schema.json") and Draft202012Validator:
            try:
                Draft202012Validator.check_schema(data)
            except Exception as e:  # noqa: BLE001
                err(f"{rel(f)}: invalid JSON Schema: {str(e)[:160]}")
                continue
            v = Draft202012Validator(data)
            for i, ex in enumerate(data.get("examples", [])):
                for e in v.iter_errors(ex):
                    err(f"{rel(f)}: examples[{i}] invalid: {e.message[:160]}")


EMAIL_RE = re.compile(r"[\w.+-]+@[A-Za-z][\w-]*\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"\+\d{1,3}[\s-]?\d{4,5}[\s-]?\d{5}")
PCT_RE = re.compile(r"\b\d+(?:\.\d+)?%")
BANNED = re.compile(r"\b(McKinsey-Style|Big Four|Deloitte|PwC|KPMG|Bain & Company|Boston Consulting)\b")
SAFE_EMAIL = ("example.com", "example.org", "noreply@anthropic.com")


def check_integrity():
    for f in ROOT.rglob("*"):
        if not f.is_file() or ".git" in f.parts or "_sources" in f.parts:
            continue
        if f.suffix not in {".md", ".json", ".yaml", ".yml", ".js", ".py"}:
            continue
        if f.name in {"validate.py", "CONVENTIONS.md"}:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for m in EMAIL_RE.finditer(text):
            if not m.group(0).endswith(SAFE_EMAIL) and "@" in m.group(0) and not m.group(0).startswith("@"):
                err(f"{rel(f)}: email address '{m.group(0)}' (personal data?)")
        if PHONE_RE.search(text):
            err(f"{rel(f)}: phone number pattern")
        for m in BANNED.finditer(text):
            warn(f"{rel(f)}: branding term '{m.group(0)}'")
        if "_sources/" in text:
            err(f"{rel(f)}: references _sources/ (dev-only folder)")
        if f.suffix == ".md":
            for line in text.splitlines():
                if PCT_RE.search(line) and not re.search(r"re-verify|source|illustrative|default|e\.g\.|threshold|target|weight|example|\b20[12]\d\b|[+<>=±]\s?\d|/-", line, re.I):
                    warn(f"{rel(f)}: unsourced percentage: {line.strip()[:110]}")


def check_sizes():
    for f in SKILLS.rglob("references/*.md"):
        n = f.read_text(encoding="utf-8").count("\n")
        if n > 400:
            warn(f"{rel(f)}: {n} lines (> 400)")


STATUS_TOKENS = {"identified", "researched", "qualified", "drafted", "QA-passed", "approved", "attempted",
                  "sent", "verified", "replied", "completed",
                  # agent hand-back statuses (handoff-contract.md) are a separate vocabulary
                  "DONE", "DONE_WITH_CONCERNS", "NEEDS_CONTEXT", "BLOCKED"}
STATUS_RE = re.compile(r"""(?:"status"\s*:\s*"|\bstatus:\s*`?)([A-Za-z_-]+)""")
DR_PATH_RE = re.compile(r"`?((?:00|10|20|30|40|50|60|70|90)_[a-z]+/[A-Za-z0-9_.<>*{}|-]+)`?")


def check_evals(skill_names):
    f = ROOT / "evals" / "cases.yaml"
    if not f.exists():
        return
    try:
        data = yaml.safe_load(f.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        err(f"evals/cases.yaml: invalid YAML: {e}")
        return
    cases = data.get("cases", data) if isinstance(data, dict) else data
    if not isinstance(cases, list):
        err("evals/cases.yaml: expected a list of cases")
        return
    for c in cases:
        cid = c.get("id", "?")
        for k in ("id", "prompt"):
            if k not in c:
                err(f"evals/cases.yaml {cid}: missing '{k}'")
        route = c.get("expected_route") or c.get("route") or c.get("expected_skills") or []
        if isinstance(route, str):
            route = re.findall(r"[a-z][a-z0-9-]+", route)
        flat = []
        for r in route if isinstance(route, list) else []:
            flat += re.findall(r"[a-z][a-z0-9-]+", r if isinstance(r, str) else json.dumps(r))
        for r in flat:
            if "-" in r and r not in skill_names and r not in {"engagement-manager"}:
                warn(f"evals/cases.yaml {cid}: route names unknown skill '{r}'")


def check_status_tokens():
    for f in list(SKILLS.rglob("*.md")) + list((ROOT / "agents").glob("*.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in STATUS_RE.finditer(line):
                tok = m.group(1)
                if tok.lower() in {"enum", "field", "the", "value", "values", "a", "an", "is", "must", "one", "of"}:
                    continue
                if tok not in STATUS_TOKENS and tok.replace("_", "-") not in STATUS_TOKENS:
                    warn(f"{rel(f)}:{i}: status value '{tok}' not in the status vocabulary")


def check_artifact_flow():
    """Every prior-artifact path consumed somewhere should be produced in some Deliverables table."""
    produced, consumed = set(), []
    for f in SKILLS.rglob("SKILL.md"):
        text = f.read_text(encoding="utf-8")
        sec = re.search(r"^## Deliverables\s*$(.*?)(?=^## )", text, re.M | re.S)
        if sec:
            produced |= {m.group(1) for m in DR_PATH_RE.finditer(sec.group(1))}
        for m in re.finditer(r"prior-artifact:\s*`?([0-9]{2}_[A-Za-z0-9_/.<>*{}|-]+)", text):
            consumed.append((f, m.group(1)))
    pats = [re.compile("^" + re.escape(p).replace(r"\*", ".*").replace(r"<", "").replace(r">", "") + "$") for p in produced]

    def made(path):
        # boot artifacts created by the router / workspace template
        if path in {"10_context/client-profile.md"} or path.startswith("00_engagement/") or "..." in path:
            return True
        if path in produced or "<" in path or "*" in path:
            return True
        stem = path.split("/")[-1]
        return any(p.endswith(stem) for p in produced) or any(rx.match(path) for rx in pats)

    for f, p in consumed:
        if not made(p):
            warn(f"{rel(f)}: consumes '{p}' but no skill's Deliverables table produces it")


def main():
    names = check_skills()
    check_evals(names)
    check_status_tokens()
    check_artifact_flow()
    check_library()
    check_agents()
    check_paths()
    check_json()
    check_integrity()
    check_sizes()
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(names)} skills · {len(errors)} errors · {len(warns)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
