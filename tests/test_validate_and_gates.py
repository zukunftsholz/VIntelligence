import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import validate

ROOT = Path(__file__).resolve().parents[1]


def minimal_design_brand(lifecycle_state="candidate", org_scale="solo"):
    data = json.loads((ROOT / "templates/brand.json").read_text(encoding="utf-8"))
    data["meta"]["org_scale"] = org_scale
    data["meta"]["lifecycle_state"] = lifecycle_state
    for domain in ("LOGO", "COL", "TYP", "VOI"):
        data["identity"][domain] = [
            {
                "id": f"{domain}-01",
                "tier": "invariant",
                "rule": "保留原件比例与留白",
                "test": "与原件样张逐项比对",
                "source": "A1",
            }
        ]
    data["assets"]["colors"] = [{"name": "ink", "hex": "#111315"}, {"name": "paper", "hex": "#FFFFFF"}]
    data["assets"]["contrast_pairs"] = [{"fg": "#111315", "bg": "#FFFFFF"}]
    return data


class ValidateAndGatesTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def test_cjk_adjacent_hex_detected(self):
        text = "主色#FF0000用于标题，辅色 #00AA55 正常，尾色#123456。"
        self.assertEqual(validate.HEX_RE.findall(text), ["#FF0000", "#00AA55", "#123456"])

    def test_vague_and_ui_word_precision(self):
        d = minimal_design_brand()
        # Safe Chinese terms must not be falsely flagged
        d["identity"]["TYP"][0]["rule"] = "采用现代主义网格排印，避免专业术语堆砌"
        res = validate.validate_brand(d, strict=True)
        self.assertTrue(res["ok"], res)

        # Real vague word must fail
        d["identity"]["TYP"][0]["rule"] = "版面保持现代与高端质感"
        res_bad = validate.validate_brand(d, strict=False)
        self.assertFalse(res_bad["ok"])
        self.assertTrue(any("模糊词" in e for e in res_bad["errors"]))

        # English word boundary: 'clean' caught, 'cleanup' not caught
        d["identity"]["TYP"][0]["rule"] = "Run cleanup before export"
        self.assertTrue(validate.validate_brand(d)["ok"])
        d["identity"]["TYP"][0]["rule"] = "Keep layout clean"
        self.assertFalse(validate.validate_brand(d)["ok"])

    def test_staged_gates_candidate_vs_release(self):
        # Stage 1 candidate without governance or signing should pass strict validation
        d = minimal_design_brand(lifecycle_state="candidate", org_scale="solo")
        res = validate.validate_brand(d, strict=True, release_check=False)
        self.assertTrue(res["ok"], res)
        self.assertFalse(res["summary"]["governance_enforced"])

        # Same data under --release-check must warn/fail on missing governance & signing
        res_rel = validate.validate_brand(d, strict=True, release_check=True)
        self.assertFalse(res_rel["ok"])
        self.assertTrue(res_rel["summary"]["governance_enforced"])

        # Org active requires dual-sign and entities
        d_org = minimal_design_brand(lifecycle_state="active", org_scale="org")
        res_org = validate.validate_brand(d_org, strict=False)
        self.assertFalse(res_org["ok"])
        self.assertTrue(any("双签" in e for e in res_org["errors"]))

    def test_stage3_web_interaction_reduced_motion_gate(self):
        d = minimal_design_brand()
        d["web_interaction"]["motion_profile"] = "spring-snappy"
        d["web_interaction"]["reduced_motion_fallback"] = ""
        res = validate.validate_brand(d)
        self.assertFalse(res["ok"])
        self.assertTrue(any("reduced_motion_fallback" in e for e in res["errors"]))

        d["web_interaction"]["reduced_motion_fallback"] = "instant-end-frame"
        self.assertTrue(validate.validate_brand(d)["ok"])

    def test_four_way_license_and_print_gates(self):
        d = minimal_design_brand(lifecycle_state="pilot")
        d["governance"] = {"assets_license": {"marks": "CC BY 4.0"}}
        d["assets"]["colors"].append({"name": "red", "hex": "#CC0000", "print_ref": {"cmyk": "0/100/100/0"}})
        res = validate.validate_brand(d)
        self.assertFalse(res["ok"])
        self.assertTrue(any("CC BY" in e for e in res["errors"]))
        self.assertTrue(any("icc_profile" in e for e in res["errors"]))

    def test_templates_contract_roundtrip_passes_strict(self):
        res = validate.validate_contract(ROOT / "templates", strict=True)
        self.assertTrue(res["ok"], res)
        self.assertGreaterEqual(res["summary"]["tokens"], 10)
        self.assertEqual(res["summary"]["components"], 1)

    def test_contract_catches_broken_alias_and_component_token(self):
        ed = self.work / "edition"
        ed.mkdir()
        (ed / "tokens.dtcg.json").write_text(json.dumps({
            "semantic": {"bg": {"$type": "color", "$value": "{primitive.missing}"}}
        }), encoding="utf-8")
        (ed / "DESIGN.md").write_text("---\nspec: test\n---\nUse {semantic.missing_ref}.\n", encoding="utf-8")
        (ed / "components.manifest.json").write_text(json.dumps({
            "components": [{"name": "Btn", "tokens": {"bg": "{semantic.nope}"}}]
        }), encoding="utf-8")
        res = validate.validate_contract(ed, strict=False)
        self.assertFalse(res["ok"])
        self.assertGreaterEqual(len(res["errors"]), 3)

    def test_cli_json_format(self):
        p = self.work / "brand.json"
        p.write_text(json.dumps(minimal_design_brand()), encoding="utf-8")
        out = subprocess.check_output(
            [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools/validate.py"), str(p), "--format", "json"],
            encoding="utf-8",
        )
        payload = json.loads(out)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["summary"]["rules"], 4)

    def test_asset_dual_track_pending_and_ai_raster_staged_gate(self):
        d = minimal_design_brand(lifecycle_state="candidate", org_scale="solo")
        d["assets"]["logos"] = [
            {"id": "draft-dit", "file": "draft-mark.png", "origin": "dit"},
            {"id": "unreviewed-svg", "file": "mark-a.svg", "origin": "ai_svg"},
            {"id": "reviewed-svg", "file": "mark-b.svg", "origin": "ai_svg", "human_reviewed": True},
            {"id": "hero-slot", "status": "pending_asset"},
        ]
        d["provenance"]["pending_assets"] = [{"slot": "hero", "ratio": "16:9"}]

        # In candidate stage (non-strict): allowed with warnings
        res_cand = validate.validate_brand(d, strict=False, release_check=False)
        self.assertTrue(res_cand["ok"], res_cand)
        self.assertTrue(any("DiT" in w for w in res_cand["warnings"]))
        self.assertTrue(any("目测确认" in w for w in res_cand["warnings"]))
        self.assertTrue(any("pending_asset" in w for w in res_cand["warnings"]))

        # Under --release-check: DiT and unreviewed AI SVG are blocked, reviewed AI SVG is allowed
        res_rel = validate.validate_brand(d, strict=False, release_check=True)
        self.assertFalse(res_rel["ok"])
        self.assertTrue(any("draft-dit" in e and "DiT" in e for e in res_rel["errors"]))
        self.assertTrue(any("unreviewed-svg" in e and "目测确认" in e for e in res_rel["errors"]))
        self.assertFalse(any("标识 reviewed-svg:" in e for e in res_rel["errors"]))
        self.assertTrue(any("pending_assets" in e for e in res_rel["errors"]))

    def test_contract_catches_tokens_css_value_drift(self):
        import shutil
        ed = self.work / "edition"
        shutil.copytree(ROOT / "templates", ed)
        css_p = ed / "tokens.css"
        css_p.write_text(css_p.read_text(encoding="utf-8").replace("#1D4ED8", "#999999"), encoding="utf-8")
        res = validate.validate_contract(ed, strict=True)
        self.assertFalse(res["ok"])
        self.assertTrue(any("数值与 tokens.dtcg.json 漂移" in e for e in res["errors"]))

    def test_minimal_example_contract_passes_strict(self):
        res = validate.validate_contract(ROOT / "examples/minimal", strict=True)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["errors"], [])
