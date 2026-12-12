#!/usr/bin/env python3
"""Optional local instruments. Start with skills/brand-spine/SKILL.md."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import build_kit
import dam
import snapshot
import validate

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".spine" / "state.json"
GUIDE = ROOT / "skills" / "brand-spine" / "SKILL.md"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def load_brand(path):
    data = load(path)
    if not isinstance(data, dict) or data.get("$spec") != validate.SPEC:
        raise ValueError("Expected " + validate.SPEC)
    return data


def save(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def state_update(status, stage, brand=None, artifacts=(), inputs=(), artifact_root=None, state_path=None):
    brand = brand or {}
    meta = brand.get("meta", {})
    matrix = list(validate.contrast_matrix(brand))
    counts = {grade: sum(row[3] == grade for row in matrix)
              for grade in ("PASS AAA", "PASS AA", "PASS LARGE", "FAIL")}
    digest = hashlib.sha256()
    for path in inputs:
        path = Path(path)
        if len(inputs) > 1:
            digest.update(path.stat().st_size.to_bytes(8, "big"))
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
    result = {
        "status": status, "stage": stage,
        "org_scale": meta.get("org_scale"),
        "lifecycle_state": meta.get("lifecycle_state"),
        "contrast_summary": counts,
        "artifacts": [{"name": p.relative_to(artifact_root).as_posix() if artifact_root else p.name,
                       "bytes": p.stat().st_size} for p in map(Path, artifacts)],
        "input_sha256": digest.hexdigest() if inputs else "",
        "swatches": sorted({c[k] for c in brand.get("assets", {}).get("colors", [])
                            for k in ("hex", "dark_hex") if re.fullmatch(r"#[0-9A-Fa-f]{6}", c.get(k) or "")}),
        "contrast_matrix": matrix,
    }
    save(state_path or STATE, result)
    return result


def strip_cmd(src, out):
    out = Path(out)
    if out.exists() and any(out.iterdir()):
        raise ValueError("Use a fresh directory for draft isolation")
    text = Path(src).read_text(encoding="utf-8-sig", errors="replace")
    fonts = re.findall(
        r"(?:\bfont(?:-family)?\b|\btypeface\b|字体|正文)\s*(?:[:：]|使用)\s*"
        r"['\"「『]?([\u4e00-\u9fffA-Za-z][\u4e00-\u9fffA-Za-z0-9 ._-]*)",
        text, re.I,
    )
    anchors = {
        "hex": sorted({c.upper() for c in validate.HEX_RE.findall(text)}),
        "fonts": sorted({f.strip(" '\"\t\r\n」』,，。；;") for f in fonts if f.strip(" '\"\t\r\n」』,，。；;")}),
        "dimensions": sorted(set(re.findall(
            r"\d+(?:\.\d+)?(?:px|rem|em|pt|mm|cm|in|dpi|ppi|vw|vh|%|x|字|ch)(?![a-z])",
            text, re.I,
        ))),
    }
    save(out / "visual-anchors.json", anchors)
    (out / "quarantined-ai-prose.md").write_text(
        "# QUARANTINED AI PROSE\n\nDo not copy into L0 or L1.\n\n" + text, encoding="utf-8")
    return anchors


def reanchor_cmd(anchors, out):
    tpl = (ROOT / "templates" / "intent-reanchor-sheet.md").read_text(encoding="utf-8")
    if anchors:
        a = load(anchors)
        extra = [f"- [ ] `{x}` — {kind}" for kind, values in
                 (("color", a.get("hex", [])), ("font", a.get("fonts", [])))
                 for x in values if f"`{x}`" not in tpl]
        tpl = tpl.replace("\n## 2.", "\n" + "\n".join(extra) + "\n\n## 2.", 1)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", encoding="utf-8") as stream:
        stream.write(tpl)


def report(result, fmt):
    if fmt == "json":
        compact = {k: v for k, v in result.items() if k not in {"swatches", "contrast_matrix"}}
        text = json.dumps(compact, separators=(",", ":"), ensure_ascii=False)
        if len(text.encode("utf-8")) >= 2048:
            compact["artifact_count"] = len(compact["artifacts"])
            compact["artifacts"] = []
            text = json.dumps(compact, separators=(",", ":"), ensure_ascii=False)
        print(text)
        return
    bar = "====" if result["status"] == "ok" else "...."
    print(f"[{bar}] {result['status']} · {result['stage']}")
    if result.get("org_scale"):
        print(f"scale={result['org_scale']} · state={result['lifecycle_state']}")
    if result.get("summary"):
        print(result["summary"])
    for color in result.get("swatches", []):
        r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
        print(f"\033[48;2;{r};{g};{b}m    \033[0m {color}")
    if result.get("contrast_matrix"):
        print("WCAG 2.2 · contrast matrix")
    for fg, bg, ratio, grade in result.get("contrast_matrix", []):
        print(f"  {fg} / {bg}  {ratio:.2f}:1  {grade}")
    for item in result["artifacts"]:
        print(f"  {item['name']}  {item['bytes']} bytes")


def _hoist_global_flags(raw):
    hoisted, rest = [], []
    i = 0
    while i < len(raw):
        arg = raw[i]
        if arg in ("--format", "--state") and i + 1 < len(raw):
            hoisted.extend([arg, raw[i + 1]])
            i += 2
        elif arg.startswith("--format=") or arg.startswith("--state="):
            hoisted.append(arg)
            i += 1
        else:
            rest.append(arg)
            i += 1
    return hoisted + rest


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    raw = _hoist_global_flags(sys.argv[1:])
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--format", choices=["tui", "json"], default="tui")
    p.add_argument("--state", help="Optional project-scoped state.json path")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("guide", help="Read the portable authoring instructions (default)")
    s = sub.add_parser("strip"); s.add_argument("draft"); s.add_argument("-o", required=True)
    s = sub.add_parser("reanchor"); s.add_argument("--anchors"); s.add_argument("-o", required=True)
    s = sub.add_parser("build", help="Copy a reviewed public edition to a new directory")
    s.add_argument("edition"); s.add_argument("-o", required=True)
    s.add_argument("--with-motion", action="store_true")
    s = sub.add_parser("compare", help="View two offline HTML works side by side without scripts")
    s.add_argument("a"); s.add_argument("b"); s.add_argument("-o", required=True)
    s = sub.add_parser("contract", help="Check DESIGN.md / tokens.dtcg.json / Figma-Stitch round-trip contract")
    s.add_argument("edition"); s.add_argument("--strict", action="store_true")
    s = sub.add_parser("diff-tokens", help="Diff baseline vs incoming tokens.dtcg.json for Figma/Stitch round-trip")
    s.add_argument("base"); s.add_argument("incoming"); s.add_argument("--brand")
    sub.add_parser("inspect")
    assets = sub.add_parser("assets").add_subparsers(dest="action", required=True)
    s = assets.add_parser("scan")
    s.add_argument("source")
    s.add_argument("--brand")
    s.add_argument("-o", required=True)
    s = sub.add_parser("snapshot")
    s.add_argument("target")
    s.add_argument("--brand")
    s.add_argument("--viewport", default="1280x720", help="Viewport WxH (e.g. 1280x720 or 390x844)")
    s.add_argument("--print-pdf", action="store_true", help="Export @page PDF instead of PNG")
    s.add_argument("--color-scheme", choices=["light", "dark"], default="light")
    s.add_argument("--reduced-motion", action="store_true")
    s.add_argument("-o", required=True)
    s = sub.add_parser("mcp")
    s.add_argument("--self-test", action="store_true")
    a = p.parse_args(raw)
    if a.cmd in (None, "guide"):
        print(json.dumps({"guide": GUIDE.relative_to(ROOT).as_posix()}) if a.format == "json"
              else GUIDE.read_text(encoding="utf-8"))
        return 0
    state_path = Path(a.state) if a.state else STATE
    extra = {}
    rc, brand, paths, inputs, stage = 0, None, [], (), a.cmd
    artifact_root = None
    try:
        if a.cmd in ("assets", "snapshot"):
            stage = "assets " + a.action if a.cmd == "assets" else a.cmd
            out = Path(a.o)
            inputs = [a.brand] if a.brand else []
            brand = load_brand(a.brand) if a.brand else None
        if a.cmd == "assets":
            if out.exists():
                raise ValueError("Choose a new asset inventory path")
            data = dam.scan_assets(a.source, brand)
            inputs.extend(Path(a.source) / item["path"] for item in data["items"])
            save(out, data)
            paths = [out]
        elif a.cmd == "snapshot":
            m = re.fullmatch(r"(\d+)x(\d+)", a.viewport)
            if not m:
                raise ValueError("Viewport must be WxH, e.g. 1280x720")
            w, h = int(m.group(1)), int(m.group(2))
            inputs.extend(snapshot.targets(a.target))
            data = snapshot.capture_snapshots(
                a.target, out, width=w, height=h,
                print_pdf=a.print_pdf, color_scheme=a.color_scheme, reduced_motion=a.reduced_motion,
            )
            paths = [out / item["path"] for item in data["snapshots"]] + [out / "snapshots.json"]
            extra["backend"] = data["backend"]
        elif a.cmd == "mcp":
            import spine_mcp
            stage = "mcp"
            if not a.self_test:
                sys.stdin.reconfigure(encoding="utf-8")
                spine_mcp.serve(sys.stdin, sys.stdout)
                return 0
            extra["summary"] = spine_mcp.self_test()
        elif a.cmd == "strip":
            inputs = (a.draft,)
            strip_cmd(a.draft, a.o)
            paths = [Path(a.o) / name for name in ("visual-anchors.json", "quarantined-ai-prose.md")]
        elif a.cmd == "reanchor":
            inputs = (a.anchors,) if a.anchors else (ROOT / "templates" / "intent-reanchor-sheet.md",)
            reanchor_cmd(a.anchors, a.o)
            paths = [a.o]
        elif a.cmd == "build":
            inputs, paths = build_kit.package(a.edition, a.o, a.with_motion)
            artifact_root = Path(a.o).resolve()
        elif a.cmd == "compare":
            inputs = (a.a, a.b)
            build_kit.compare(a.a, a.b, a.o)
            paths = [a.o]
        elif a.cmd == "contract":
            res = validate.validate_contract(a.edition, strict=a.strict)
            extra["contract"] = res["summary"]
            extra["errors"] = res["errors"]
            extra["warnings"] = res["warnings"]
            extra["summary"] = (
                f"tokens={res['summary'].get('tokens', 0)} · "
                f"components={res['summary'].get('components', 0)} · "
                f"errors={len(res['errors'])} · warnings={len(res['warnings'])}"
            )
            if not res["ok"]:
                rc = 1
        elif a.cmd == "diff-tokens":
            inputs = (a.base, a.incoming)
            res = validate.diff_tokens(a.base, a.incoming, brand_path=a.brand)
            extra["diff"] = {
                "added": res["added"],
                "removed": res["removed"],
                "changed_count": len(res["changed"]),
                "contrast_checks": res["contrast_checks"],
            }
            extra["errors"] = res["errors"]
            extra["warnings"] = res["warnings"]
            extra["summary"] = (
                f"added={len(res['added'])} · removed={len(res['removed'])} · "
                f"changed={len(res['changed'])} · errors={len(res['errors'])}"
            )
            if not res["ok"]:
                rc = 1
        elif state_path.exists():
            report(load(state_path), a.format)
            return 0
        status = "empty" if a.cmd == "inspect" else ("error" if rc else "ok")
        result = state_update(status, stage, brand, paths, inputs, artifact_root, state_path=state_path)
        if extra:
            result.update(extra)
            save(state_path, result)
    except (OSError, ValueError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        result = state_update("error", stage, state_path=state_path)
        rc = 1
    report(result, a.format)
    return rc


if __name__ == "__main__":
    sys.exit(main())
