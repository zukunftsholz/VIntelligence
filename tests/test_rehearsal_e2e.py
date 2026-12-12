import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import validate  # noqa: E402


class RehearsalE2ETest(unittest.TestCase):
    """Machine-verifiable rehearsal checks corresponding to docs/07-rehearsal.md."""

    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def test_rehearsal_1_design_first_seed_without_culture_or_rights(self):
        seed_brand = json.loads((ROOT / "templates/brand.json").read_text(encoding="utf-8"))
        seed_brand["meta"]["name"] = "黑白复印演练"
        seed_brand["meta"]["org_scale"] = "solo"
        seed_brand["meta"]["lifecycle_state"] = "seed"
        for domain, rule in (
            ("LOGO", "黑白复印 16mm 以上使用主标，禁止压扁"),
            ("COL", "黑白印刷仅用纯黑 #111111 与白纸 #FFFFFF"),
            ("TYP", "正文 Noto Sans SC 不小于 9pt，行距 1.5"),
            ("VOI", "通知语气直接明确，小字可删但地址不可删"),
        ):
            seed_brand["identity"][domain] = [
                {
                    "id": f"{domain}-01",
                    "tier": "invariant",
                    "rule": rule,
                    "test": "实印一页黑白复印件逐项核对",
                    "source": "A1",
                }
            ]
        seed_brand["assets"]["colors"] = [
            {"name": "ink", "hex": "#111111"},
            {"name": "paper", "hex": "#FFFFFF"},
        ]
        seed_brand["assets"]["contrast_pairs"] = [{"fg": "#111111", "bg": "#FFFFFF"}]

        # Stage 1 seed without culture/governance passes strict design check
        res = validate.validate_brand(seed_brand, strict=True, release_check=False)
        self.assertTrue(res["ok"], res)
        self.assertFalse(res["summary"]["governance_enforced"])

        # Release-check activates Stage 4 governance & steward gates
        rel = validate.validate_brand(seed_brand, strict=True, release_check=True)
        self.assertFalse(rel["ok"])
        self.assertTrue(rel["summary"]["governance_enforced"])

    def test_rehearsal_5_web_interaction_contract_strict(self):
        res = validate.validate_contract(ROOT / "templates", strict=True)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["warnings"], [])
        self.assertGreater(res["summary"]["tokens"], 0)
        self.assertGreater(res["summary"]["components"], 0)
        design_lines = (ROOT / "templates/DESIGN.md").read_text(encoding="utf-8").splitlines()
        self.assertLessEqual(len(design_lines), 500)

    def test_rehearsal_6_figma_stitch_roundtrip_blocks_bare_hex_and_low_contrast(self):
        base_path = ROOT / "templates/tokens.dtcg.json"
        base_data = json.loads(base_path.read_text(encoding="utf-8"))

        # Case A: Designer adds a bare hex in semantic.* -> must be blocked
        bad_hex = copy.deepcopy(base_data)
        bad_hex["semantic"]["brand"]["accent"]["$value"]["light"] = "#7C3AED"
        bad_hex_path = self.work / "bad_hex.dtcg.json"
        bad_hex_path.write_text(json.dumps(bad_hex, ensure_ascii=False, indent=2), encoding="utf-8")
        res_hex = validate.diff_tokens(base_path, bad_hex_path)
        self.assertTrue(res_hex["errors"], "Bare hex in semantic.* should be rejected")

        # Case B: Designer lightens neutral-900 primitive so light-mode contrast fails WCAG AA -> must be blocked
        bad_contrast = copy.deepcopy(base_data)
        bad_contrast["primitive"]["color"]["neutral-900"]["$value"] = "#CCCCCC"
        bad_contrast_path = self.work / "bad_contrast.dtcg.json"
        bad_contrast_path.write_text(json.dumps(bad_contrast, ensure_ascii=False, indent=2), encoding="utf-8")
        res_contrast = validate.diff_tokens(base_path, bad_contrast_path)
        self.assertTrue(res_contrast["errors"], "Low-contrast primitive tweak should fail WCAG re-check")

        # Case C: Designer makes a contrast-safe primitive tweak -> passes cleanly with diff
        safe = copy.deepcopy(base_data)
        safe["primitive"]["color"]["brand-600"]["$value"] = "#1E40AF"
        safe_path = self.work / "safe.dtcg.json"
        safe_path.write_text(json.dumps(safe, ensure_ascii=False, indent=2), encoding="utf-8")
        res_safe = validate.diff_tokens(base_path, safe_path)
        self.assertEqual(res_safe["errors"], [])
        self.assertTrue(any("brand-600" in str(ch) for ch in res_safe["changed"]))
