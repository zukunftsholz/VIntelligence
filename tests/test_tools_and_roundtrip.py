import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import build_kit, dam, snapshot, spine, spine_mcp, triage

ROOT = Path(__file__).resolve().parents[1]


def minimal_jpeg_bytes(width=320, height=180):
    # Minimal valid SOI + SOF0 + EOI JPEG header for dimension parsing tests
    sof0_payload = struct.pack(">BHHB", 8, height, width, 1)
    sof0 = b"\xff\xc0" + struct.pack(">H", len(sof0_payload) + 2) + sof0_payload
    return b"\xff\xd8" + sof0 + b"\xff\xd9"


class ToolsAndRoundtripTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def test_blindspots_no_bom_and_four_stage_order(self):
        raw = (ROOT / "catalog/blindspots.json").read_bytes()
        self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), "blindspots.json must not contain UTF-8 BOM")
        cat = json.loads(raw.decode("utf-8"))
        # Design areas precede L0, DIG precedes GOV
        order = cat["area_order"]
        self.assertLess(order.index("LOGO"), order.index("L0"))
        self.assertLess(order.index("L0"), order.index("DIG"))
        self.assertLess(order.index("DIG"), order.index("GOV"))
        ids = {item["id"] for item in cat["items"]}
        self.assertTrue({"BS-DIG-05", "BS-DIG-06", "BS-DIG-07"} <= ids)

    def test_strip_cjk_fonts_hex_and_extended_units(self):
        draft = self.work / "draft.md"
        draft.write_text(
            "主色#1D4ED8用于标题\n字体：思源黑体\n正文使用 霞鹜文楷\n"
            "font-family: 'Inter', sans-serif\n尺寸 1.5em, 2cm, 300dpi, 12pt\n",
            encoding="utf-8",
        )
        out = self.work / "strip_out"
        anchors = spine.strip_cmd(draft, out)
        self.assertIn("#1D4ED8", anchors["hex"])
        self.assertIn("思源黑体", anchors["fonts"])
        self.assertIn("霞鹜文楷", anchors["fonts"])
        self.assertIn("Inter", anchors["fonts"])
        for unit in ("1.5em", "2cm", "300dpi", "12pt"):
            self.assertIn(unit, anchors["dimensions"])

    def test_spine_state_isolation_and_contract_cli(self):
        state_file = self.work / "project_a.state.json"
        out = subprocess.check_output(
            [
                sys.executable, "-B", "-X", "utf8",
                str(ROOT / "tools/spine.py"),
                "--format", "json",
                "--state", str(state_file),
                "contract", str(ROOT / "templates"), "--strict",
            ],
            encoding="utf-8",
        )
        payload = json.loads(out)
        self.assertEqual(payload["status"], "ok")
        self.assertTrue(state_file.is_file())

    def test_dam_extended_formats_and_jpeg_dimensions(self):
        assets = self.work / "assets"
        assets.mkdir()
        (assets / "favicon.ico").write_bytes(b"\x00\x00\x01\x00")
        (assets / "manual.pdf").write_bytes(b"%PDF-1.4\n")
        (assets / "poster.jpg").write_bytes(minimal_jpeg_bytes(640, 480))
        (assets / "logo-full.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 40"></svg>', encoding="utf-8"
        )
        inv = dam.scan_assets(assets)
        by_path = {item["path"]: item for item in inv["items"]}
        self.assertEqual(by_path["favicon.ico"]["role"], "favicon")
        self.assertEqual(by_path["manual.pdf"]["role"], "other")
        self.assertEqual((by_path["poster.jpg"]["width"], by_path["poster.jpg"]["height"]), (640, 480))
        self.assertEqual((by_path["logo-full.svg"]["width"], by_path["logo-full.svg"]["height"]), (120.0, 40.0))

    def test_snapshot_browser_env_override(self):
        fake_browser = self.work / "fake-chrome"
        fake_browser.write_text("#!/bin/sh\n", encoding="utf-8")
        old = os.environ.get("SPINE_BROWSER")
        try:
            os.environ["SPINE_BROWSER"] = str(fake_browser)
            self.assertEqual(snapshot.find_browser(), str(fake_browser))
        finally:
            if old is None:
                os.environ.pop("SPINE_BROWSER", None)
            else:
                os.environ["SPINE_BROWSER"] = old

    def test_triage_end_to_end_stateless(self):
        brand_path = self.work / "brand.json"
        data = json.loads((ROOT / "templates/brand.json").read_text(encoding="utf-8"))
        for dom in ("LOGO", "COL", "TYP", "VOI"):
            data["identity"][dom] = [{"id": f"{dom}-01", "tier": "invariant", "rule": "保留原件", "test": "核对原件", "source": "A1"}]
        data["assets"]["contrast_pairs"] = [{"fg": "#000000", "bg": "#FFFFFF"}]
        brand_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

        draft = self.work / "old.md"
        draft.write_text("# 杂项\n按钮悬停时使用 4px 圆角。\n以用户为中心极致体验。\n", encoding="utf-8")
        ledger = self.work / "residue.json"
        export_dir = self.work / "exported"

        def run_triage(*args):
            return subprocess.run(
                [sys.executable, "-B", "-X", "utf8", str(ROOT / "tools/triage.py"), *args],
                capture_output=True, encoding="utf-8", check=True,
            )

        run_triage("gate", str(brand_path))
        run_triage("init", str(brand_path), str(draft), "-o", str(ledger))
        run_triage("park", str(ledger), "--bucket", "UI", "--to", "product", "--signals-checked")
        run_triage("drop", str(ledger), "--bucket", "NOISE", "--why", "noise")
        run_triage("export", str(ledger), "-o", str(export_dir))
        self.assertTrue((export_dir / "downstream-product.md").is_file())
        self.assertTrue((export_dir / "residue-report.md").is_file())

    def test_mcp_8_tools_and_contract_check(self):
        self.assertEqual(spine_mcp.self_test(), "PASS: initialize, 8 tools, spine_inspect")
        res = spine_mcp.call("spine_check_contract", {"edition": str(ROOT / "templates"), "strict": True})
        self.assertFalse(res["isError"], res)
        parsed = json.loads(res["content"][0]["text"])
        self.assertTrue(parsed["ok"])

    def test_triage_ui_kw_chinese_safe_terms(self):
        # Safe Chinese terms must not be misclassified as UI
        self.assertEqual(triage.classify("品牌标识错误示范须并排标注"), "BRAND")
        self.assertNotEqual(triage.classify("动效在静态状态下保持完整语义"), "UI")
        # Real UI fragment is still classified as UI
        self.assertEqual(triage.classify("按钮悬停态使用 4px 圆角"), "UI")

    def test_compare_inlines_local_svg_under_strict_csp(self):
        ed = self.work / "cmp_ed"
        ed.mkdir()
        (ed / "mark.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"></svg>', encoding="utf-8")
        a = ed / "a.html"
        b = ed / "b.html"
        a.write_text('<html><body><img src="mark.svg"></body></html>', encoding="utf-8")
        b.write_text('<html><body><p>B</p></body></html>', encoding="utf-8")
        out = self.work / "compare.html"
        build_kit.compare(a, b, out)
        rendered = out.read_text(encoding="utf-8")
        self.assertIn("data:image/svg+xml;base64,", rendered)

    def test_diff_tokens_roundtrip_blocks_bare_hex_and_wcag_regression(self):
        base = ROOT / "templates/tokens.dtcg.json"
        data = json.loads(base.read_text(encoding="utf-8"))

        # 1) Clean primitive tweak with high contrast passes
        good = json.loads(json.dumps(data))
        good["primitive"]["color"]["brand-600"]["$value"] = "#1E40AF"
        good_p = self.work / "good.json"
        good_p.write_text(json.dumps(good), encoding="utf-8")
        res_good = spine_mcp.call("spine_diff_tokens", {"base": str(base), "incoming": str(good_p)})
        self.assertFalse(res_good["isError"], res_good)
        payload = json.loads(res_good["content"][0]["text"])
        self.assertEqual(len(payload["changed"]), 1)
        self.assertTrue(payload["ok"])

        # 2) Bare hex injected in semantic.* is blocked
        bare = json.loads(json.dumps(data))
        bare["semantic"]["brand"]["accent"]["$value"]["light"] = "#FF00FF"
        bare_p = self.work / "bare.json"
        bare_p.write_text(json.dumps(bare), encoding="utf-8")
        res_bare = spine_mcp.call("spine_diff_tokens", {"base": str(base), "incoming": str(bare_p)})
        self.assertTrue(res_bare["isError"])
        self.assertTrue(any("裸色值" in e for e in json.loads(res_bare["content"][0]["text"])["errors"]))

        # 3) WCAG contrast regression (light gray text on white canvas) is blocked
        low = json.loads(json.dumps(data))
        low["primitive"]["color"]["neutral-900"]["$value"] = "#CCCCCC"
        low_p = self.work / "low.json"
        low_p.write_text(json.dumps(low), encoding="utf-8")
        res_low = spine_mcp.call("spine_diff_tokens", {"base": str(base), "incoming": str(low_p)})
        self.assertTrue(res_low["isError"])
        self.assertTrue(any("WCAG" in e for e in json.loads(res_low["content"][0]["text"])["errors"]))

    def test_snapshot_multi_mode_browser_args(self):
        args_pdf = snapshot.build_browser_args(
            "/usr/bin/chrome", self.work / "pub.html", self.work / "pub.pdf", self.work / "prof",
            width=390, height=844, print_pdf=True, color_scheme="dark", reduced_motion=True,
        )
        self.assertIn("--window-size=390,844", args_pdf)
        self.assertIn("--force-dark-mode", args_pdf)
        self.assertIn("--force-prefers-reduced-motion", args_pdf)
        self.assertIn("--no-pdf-header-footer", args_pdf)
        self.assertTrue(any(a.startswith("--print-to-pdf=") for a in args_pdf))

    def test_dam_webp_vp8x_and_vp8l_dimensions(self):
        # VP8X header: RIFF + size + WEBP + VP8X + chunk_size(10) + flags(4) + w-1(3 LE) + h-1(3 LE)
        vp8x = b"RIFF" + struct.pack("<I", 22) + b"WEBP" + b"VP8X" + struct.pack("<I", 10) + b"\x00\x00\x00\x00" + (800 - 1).to_bytes(3, "little") + (600 - 1).to_bytes(3, "little")
        p1 = self.work / "hero.webp"
        p1.write_bytes(vp8x)
        self.assertEqual(dam.webp_size(p1), (800, 600))

        # VP8L header: signature 0x2f + 14-bit (w-1) | (h-1)<<14
        bits = (320 - 1) | ((240 - 1) << 14)
        vp8l = b"RIFF" + struct.pack("<I", 17) + b"WEBP" + b"VP8L" + struct.pack("<I", 5) + b"\x2f" + bits.to_bytes(4, "little")
        p2 = self.work / "icon.webp"
        p2.write_bytes(vp8l)
        self.assertEqual(dam.webp_size(p2), (320, 240))
