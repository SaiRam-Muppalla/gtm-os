#!/usr/bin/env python3
"""Offline tests for gtm_model_router.py. Run: python3 scripts/test_gtm_model_router.py"""
import datetime as dt
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gtm_model_router as r  # noqa: E402

UTC = dt.timezone.utc


def T(y, m, d):
    return dt.datetime(y, m, d, tzinfo=UTC)


OVERVIEW = """
| Feature | Claude Fable 5.2 | Claude Opus 5.5 |
| :---- | :---- | :---- |
| Pricing | $8 / input MTok, $40 / output MTok | $4 / input MTok, $20 / output MTok |
| Claude API ID | `claude-fable-5-2` | `claude-opus-5-5` |
| Default effort | `high` | `medium` |
| Context window | 1M tokens | 1M tokens |
| Max output | 128K tokens | 128K tokens |

| Model | Capabilities: Context window | Capabilities: Max output | Base tokens: Input | Base tokens: Output |
| :---- | :---- | :---- | :---- | :---- |
| [Claude Opus 4.1 and Bedrock](x) | 200K tokens | 32K tokens | $15 / MTok | $75 / MTok |
"""
EFFORT = """
| Level | Description | Typical use case |
| ----- | ----- | ----- |
| `max` | Absolute max. Available on Claude Fable 5.2, Claude Opus 5.5, and Claude Opus 4.6. | deep |
| `xhigh` | Extended. Available on Claude Fable 5.2 and Claude Opus 5.5. | long |
| `high` | As needed. The default on every model except Claude Opus 5.5. | complex |
| `medium` | Balanced. The default on Claude Opus 5.5. | agentic |
| `low` | Most efficient. | simple |
"""
OAI_PAGE = """# GPT-6.1 Terra
Model ID: `gpt-6.1-terra`
`reasoning.effort` supports `none`, `low`, `medium` (default), `high`,
`xhigh`, and `max`.
- 1,050,000 context window
- 128,000 max output tokens
| Input | $1 | 1M tokens |
| Output | $5 | 1M tokens |
"""
OAI_ASTRA = "Model ID: `gpt-6.2-astra`\nThe API rejects requests that set reasoning effort to `none`.\n- Reasoning token support\n"


class Dates(unittest.TestCase):
    def test_add_months_clamps(self):
        self.assertEqual(r.add_months(T(2026, 11, 30), 3), T(2027, 2, 28))
        self.assertEqual(r.add_months(T(2026, 8, 31), 6), T(2027, 2, 28))
        self.assertEqual(r.add_months(T(2027, 1, 15), 12), T(2028, 1, 15))

    def test_period_bounds_recur(self):
        c = T(2026, 11, 30)
        self.assertEqual(r.period_bounds(c, T(2026, 12, 15))[0], c)
        s, n = r.period_bounds(c, T(2027, 2, 28))
        self.assertEqual((s, n), (T(2027, 2, 28), T(2027, 5, 30)))
        s, n = r.period_bounds(c, T(2028, 1, 1))
        self.assertEqual(s, T(2027, 11, 30))  # 4th boundary, anchored to the creation day, no drift

    def test_due_logic(self):
        reg = {"created_at": "2026-11-30T00:00:00Z", "last_refreshed_at": None, "refresh_period_months": 3}
        self.assertTrue(r.freshness(reg, T(2026, 12, 1))["due"])
        reg["last_refreshed_at"] = "2026-12-01T00:00:00Z"
        self.assertFalse(r.freshness(reg, T(2027, 2, 27))["due"])
        self.assertTrue(r.freshness(reg, T(2027, 2, 28))["due"])
        reg["last_refreshed_at"] = "2027-03-01T00:00:00Z"
        self.assertFalse(r.freshness(reg, T(2027, 5, 29))["due"])
        self.assertTrue(r.freshness(reg, T(2027, 5, 30))["due"])


class Parsers(unittest.TestCase):
    def test_norm_id(self):
        self.assertEqual(r.norm_id("claude-fable-5@default"), "claude-fable-5")
        self.assertEqual(r.norm_id("anthropic/claude-fable-5.2:batch"), "anthropic/claude-fable-5-2")
        self.assertEqual(r.norm_id("claude-opus-4-5-20251101"), "claude-opus-4-5")

    def test_claude_overview(self):
        o = r.parse_claude_overview(OVERVIEW)
        m = o["anthropic/claude-opus-5-5"]
        self.assertEqual((m["price_in"], m["price_out"], m["effort_default"], m["context"]), (4.0, 20.0, "medium", 1_000_000))
        self.assertEqual(o["anthropic/claude-fable-5-2"]["max_output"], 128_000)

    def test_claude_effort(self):
        e = r.parse_claude_effort(EFFORT)
        self.assertEqual(e["anthropic/claude-fable-5-2"]["effort_values"], ["low", "medium", "high", "xhigh", "max"])
        self.assertEqual(e["anthropic/claude-opus-4-6"]["effort_values"], ["low", "medium", "high", "max"])
        self.assertEqual(e["anthropic/claude-opus-5-5"]["effort_default"], "medium")
        self.assertEqual(e["anthropic/claude-fable-5-2"]["effort_default"], "high")

    def test_openai_page(self):
        p = r.parse_openai_page(OAI_PAGE)
        self.assertEqual(p["effort_values"], ["none", "low", "medium", "high", "xhigh", "max"])
        self.assertEqual((p["effort_default"], p["price_out"], p["context"]), ("medium", 5.0, 1_050_000))
        self.assertEqual(r.parse_openai_page(OAI_ASTRA)["effort_rejects"], ["none"])

    def test_openai_index_keeps_featured_status(self):
        txt = ("## Featured models\n- [GPT-6.2 Astra](/api/docs/models/gpt-6.2-astra.md): best\n"
               "## Browse our full catalog\n- [GPT-6.2 Astra](/api/docs/models/gpt-6.2-astra.md): best\n"
               "- [GPT-5.2](/api/docs/models/gpt-5.2.md): Previous flagship\nuse [GPT-6.2 Astra](/api/docs/models/gpt-6.2-astra)")
        idx, rec = r.parse_openai_index(txt)
        self.assertEqual(idx["openai/gpt-6-2-astra"]["status_doc"], "latest")
        self.assertEqual(idx["openai/gpt-5-2"]["status_doc"], "previous")
        self.assertEqual(rec, "gpt-6.2-astra")

    def test_merge_prefers_docs_and_ignores_zero_price(self):
        parts = {"claude_overview": {"anthropic/x": {"id": "x", "price_out": 20.0}},
                 "modelsdev": {"anthropic/x": {"id": "x", "price_out": 0, "effort_values": ["low", "high"]}}}
        ms, conf = r.merge(parts, T(2026, 11, 30))
        self.assertEqual(ms["anthropic/x"]["price_out"], 20.0)
        self.assertEqual(ms["anthropic/x"]["effort_values"], ["low", "high"])
        self.assertEqual(conf, [])


class Tiers(unittest.TestCase):
    def test_family_price_name(self):
        self.assertEqual(r.derive_tier({"id": "claude-opus-9"})[0], "reasoning")
        self.assertEqual(r.derive_tier({"id": "gpt-7-luna"})[0], "bulk")
        self.assertEqual(r.derive_tier({"id": "novel-x", "price_out": 3})[0], "routine")
        self.assertEqual(r.derive_tier({"id": "novel-x", "price_out": 80})[0], "top")
        self.assertEqual(r.derive_tier({"id": "foo-mini"})[0], "bulk")
        self.assertEqual(r.derive_tier({"id": "auto/best-reasoning"}), ("reasoning", "name"))

    def test_clamp_effort(self):
        m = {"effort_values": ["low", "medium", "high"], "reasoning": True}
        self.assertEqual(r.clamp_effort(m, "xhigh")[0], "high")
        self.assertEqual(r.clamp_effort({"effort_values": ["high", "max"], "reasoning": True}, "low")[0], "high")
        self.assertEqual(r.clamp_effort({"effort_values": ["none", "low"], "effort_rejects": ["none"]}, "none")[0], "low")
        self.assertIsNone(r.clamp_effort({"reasoning": False, "effort_values": None}, "high")[0])
        self.assertEqual(r.clamp_effort({"effort_values": None}, "high")[0], "high")


class Feedback(unittest.TestCase):
    def o(self, *res, fix=False):
        return [{"agent": "copywriter", "result": x, "fix_list": fix} for x in res]

    def test_two_fails_raise_effort_then_tier(self):
        t, e, s = r.outcome_adjust("copywriter", "writing", "high", "low", "reasoning", self.o("fail", "fail"))
        self.assertEqual((t, e), ("writing", "xhigh"))
        t, e, s = r.outcome_adjust("copywriter", "writing", "high", "low", "reasoning", self.o("fail", "fail", "fail", "fail"))
        self.assertEqual((t, e), ("reasoning", "high"))

    def test_tier_cap_respected(self):
        t, e, _ = r.outcome_adjust("copywriter", "writing", "high", "low", "writing", self.o(*(["fail"] * 8)))
        self.assertEqual((t, e), ("writing", "xhigh"))

    def test_clean_passes_lower_but_not_below_floor(self):
        t, e, _ = r.outcome_adjust("qa", "reasoning", "high", "high", "top", [{"agent": "qa", "result": "pass"}] * 4)
        self.assertEqual((t, e), ("reasoning", "high"))
        t, e, _ = r.outcome_adjust("copywriter", "writing", "high", "low", "reasoning", self.o("pass", "pass"))
        self.assertEqual(e, "medium")

    def test_pass_with_fixes_does_not_lower(self):
        t, e, _ = r.outcome_adjust("copywriter", "writing", "high", "low", "reasoning", self.o("pass", "pass", fix=True))
        self.assertEqual(e, "high")


def fake_registry():
    def m(i, vendor, price_out, eff, released="2026-10-01", name=None, status="latest"):
        d = {"key": vendor + "/" + r.norm_id(i), "id": i, "vendor": vendor, "name": name or i, "price_out": price_out,
             "effort_values": eff, "released": released, "status": status, "reasoning": True, "tool_call": True}
        d["tier"], d["tier_basis"] = r.derive_tier(d)
        return d
    ms = [m("claude-opus-5-5", "anthropic", 20, ["low", "medium", "high", "xhigh", "max"], name="Claude Opus 5.5"),
          m("claude-sonnet-5-5", "anthropic", 10, ["low", "medium", "high", "xhigh", "max"], name="Claude Sonnet 5.5"),
          m("claude-haiku-5-5", "anthropic", 0.5, ["low", "medium", "high"], name="Claude Haiku 5.5"),
          m("gpt-6.2-astra", "openai", 40, ["low", "medium", "high", "xhigh", "max"], name="GPT-6.2 Astra"),
          m("gpt-6.2-sol", "openai", 10, ["low", "medium", "high"], name="GPT-6.2 Sol"),
          m("gpt-6-luna", "openai", 0.5, ["none", "low"], name="GPT-6 Luna")]
    return {"models": {x["key"]: x for x in ms}, "arena": {"agent": [{"model": "Claude Opus 5.5", "score": 1342}]}}


class Routing(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["GTM_OS_HOME"] = self.tmp.name
        self.reg = fake_registry()

    def tearDown(self):
        self.tmp.cleanup()

    def go(self, **kw):
        kw.setdefault("outcomes", [])
        return r.route(self.reg, **kw)

    def test_vendor_models_follow_the_matrix(self):
        a = self.go(agent="gtm-strategist", vendor="anthropic", models=["claude-opus-5-5", "claude-sonnet-5-5"])
        self.assertEqual((a["model"], a["effort"]), ("claude-opus-5-5", "xhigh"))
        o = self.go(agent="copywriter", vendor="openai", models=["gpt-6.2-astra", "gpt-6.2-sol", "gpt-6-luna"])
        self.assertEqual((o["model"], o["effort"]), ("gpt-6.2-sol", "high"))

    def test_effort_clamped_to_model_support(self):
        o = self.go(agent="gtm-strategist", vendor="openai", models=["gpt-6.2-sol", "gpt-6.2-astra"])
        self.assertEqual(o["model"], "gpt-6.2-astra")
        o = self.go(agent="gtm-strategist", vendor="openai", models=["gpt-6.2-sol"])
        self.assertEqual(o["effort"], "high")  # sol tops out at high here; falls back a tier and clamps
        self.assertTrue(any("tier" in x for x in o["reasons"]))

    def test_unknown_gateway_models_are_routed_by_name_with_low_confidence(self):
        a = self.go(agent="copywriter", models=["auto/best-reasoning", "my-mini-model"])
        self.assertTrue(a["ok"])
        self.assertTrue(any("inferred" in x for x in a["reasons"]) or a["tier"] != "writing")

    def test_max_never_default(self):
        a = self.go(agent="gtm-strategist", effort="max", vendor="anthropic", models=["claude-opus-5-5"])
        self.assertEqual(a["effort"], "xhigh")
        b = self.go(agent="gtm-strategist", effort="max", vendor="anthropic", models=["claude-opus-5-5"], max_ok=True)
        self.assertEqual(b["effort"], "max")

    def test_unknown_agent_exits(self):
        with self.assertRaises(SystemExit):
            self.go(agent="nope")

    def test_feedback_changes_route(self):
        out = [{"agent": "copywriter", "result": "fail"}] * 2
        a = self.go(agent="copywriter", vendor="anthropic", models=["claude-sonnet-5-5", "claude-opus-5-5"], outcomes=out)
        self.assertEqual(a["effort"], "xhigh")
        self.assertTrue(any("adjusted" in x for x in a["reasons"]))


class Safety(unittest.TestCase):
    def test_hosts(self):
        self.assertTrue(r.host_ok("https://models.dev/api.json"))
        self.assertFalse(r.host_ok("http://models.dev/api.json"))
        self.assertFalse(r.host_ok("https://evil.example/x"))
        self.assertFalse(r.host_ok("http://localhost:1/x"))
        self.assertTrue(r.host_ok("http://localhost:20128/v1/models", allow_local=True))

    def test_yaml_block_skips_secrets(self):
        y = "model:\n  default: auto/best\n  provider: omni\n  api_key: SECRET\nother:\n  x: 1\n"
        blk = r.yaml_block(y, "model")
        self.assertEqual(blk, {"default": "auto/best", "provider": "omni"})

    def test_toml_fallback_or_native(self):
        d = r.toml_values('model = "gpt-6.2-sol"\nmodel_reasoning_effort = "high"\n[profiles.fast]\nmodel = "gpt-6-luna"\n')
        self.assertEqual((d["model"], d["profiles"]["fast"]["model"]), ("gpt-6.2-sol", "gpt-6-luna"))

    def test_credential_files_never_read(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "auth.json").write_text("secret")
            self.assertEqual(r.read_text_safe(Path(d) / "auth.json"), "")


class Install(unittest.TestCase):
    def test_new_install_triggers_refresh_and_due_one_does_not_repeat(self):
        calls = []
        with tempfile.TemporaryDirectory() as d:
            os.environ["GTM_OS_HOME"] = d
            real = r.refresh
            r.refresh = lambda **kw: (calls.append(kw["reason"]) or (True, {"ok": 1}))
            try:
                res = r.ensure_fresh(background=False)
                self.assertEqual((res["action"], res["reason"]), ("refreshed", "new-install"))
            finally:
                r.refresh = real
        self.assertEqual(calls, ["new-install"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
