"""Local asset inventory. Roles inferred from names are suggestions."""
import collections
import hashlib
import json
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

FONTS = {".woff2", ".woff", ".ttf", ".otf"}
EXTENSIONS = FONTS | {".svg", ".png", ".jpg", ".jpeg", ".webp", ".ico", ".avif", ".pdf"}
SVG = "http://www.w3.org/2000/svg"


def manifest(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


def role_for(path, logos):
    ext = path.suffix.lower()
    if ext in FONTS:
        return "font"
    if ext == ".ico":
        return "favicon"
    variant = logos.get(path.name, "")
    name = (variant + " " + path.stem).lower()
    for pattern, role in [("favicon|maskable", "favicon"), ("mono|currentcolor", "mark-mono"),
                          ("glyph|symbol|icon", "mark-glyph"), ("specimen|preview|sample|poster", "specimen"),
                          ("logo|mark|primary|full|lockup", "mark-full")]:
        if re.search(pattern, name):
            return role
    return "mark-full" if path.name in logos else "other"


def svg_info(path):
    root = ET.parse(path).getroot()
    if root.tag not in ("svg", "{%s}svg" % SVG):
        raise ValueError("not SVG")
    box = root.get("viewBox", "").strip()
    dims = re.split(r"[\s,]+", box)
    info = {"viewBox": box}
    for index, key in enumerate(("width", "height"), 2):
        value = root.get(key, "")
        if not re.fullmatch(r"(?:\d*\.)?\d+(?:px)?", value):
            value = dims[index] if len(dims) == 4 else "0"
        info[key] = float(value.rstrip("px"))
    return root, info


def jpeg_size(path):
    with path.open("rb") as stream:
        if stream.read(2) != b"\xff\xd8":
            raise ValueError("invalid JPEG SOI")
        while True:
            b = stream.read(1)
            if not b:
                raise ValueError("JPEG SOF not found")
            while b != b"\xff":
                b = stream.read(1)
                if not b:
                    raise ValueError("JPEG SOF not found")
            while b == b"\xff":
                b = stream.read(1)
                if not b:
                    raise ValueError("JPEG SOF not found")
            marker = b[0]
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                continue
            seg_len = struct.unpack(">H", stream.read(2))[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                data = stream.read(5)
                if len(data) < 5:
                    raise ValueError("truncated JPEG SOF")
                height, width = struct.unpack(">HH", data[1:5])
                return width, height
            stream.seek(seg_len - 2, 1)



def webp_size(path):
    with path.open("rb") as stream:
        header = stream.read(30)
    if len(header) < 16 or header[:4] != b"RIFF" or header[8:12] != b"WEBP":
        raise ValueError("invalid WebP RIFF header")
    chunk = header[12:16]
    if chunk == b"VP8X" and len(header) >= 30:
        w = 1 + int.from_bytes(header[24:27], "little")
        h = 1 + int.from_bytes(header[27:30], "little")
        return w, h
    if chunk == b"VP8L" and len(header) >= 25 and header[20] == 0x2F:
        bits = int.from_bytes(header[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8 " and len(header) >= 30 and header[23:26] == b"\x9d\x01\x2a":
        w, h = struct.unpack("<HH", header[26:30])
        return w & 0x3FFF, h & 0x3FFF
    raise ValueError("unsupported or truncated WebP chunk")

def scan_assets(assets_dir, brand_data=None):
    base = Path(assets_dir)
    if not base.is_dir():
        raise NotADirectoryError(str(base))
    brand = brand_data or {}
    logos = {Path(x["file"]).name: x.get("variant", "") for x in brand.get("assets", {}).get("logos", []) if x.get("file")}
    ledger = brand.get("governance", {}).get("assets_license", {})
    items, warnings = [], []
    vectors = set()
    for path in sorted(base.rglob("*")):
        ext = path.suffix.lower()
        if ext not in EXTENSIONS or path.is_symlink() or not path.is_file():
            continue
        rel = path.relative_to(base).as_posix()
        role = role_for(path, logos)
        slot = "fonts" if role == "font" else "marks" if role.startswith("mark-") or role == "favicon" else "content"
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
        item = dict(path=rel, role=role, license_slot=slot, license=ledger.get(slot, ""),
                    bytes=path.stat().st_size, sha256=digest.hexdigest())
        if not item["license"] or not item["license"].strip():
            warnings.append(f"{rel}: missing license ({slot})")
        try:
            if ext == ".svg":
                item.update(svg_info(path)[1])
                vectors.add(role)
            elif ext == ".png":
                with path.open("rb") as stream:
                    header = stream.read(24)
                if len(header) != 24 or header[:16] != b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR":
                    raise ValueError("invalid PNG IHDR")
                item["width"], item["height"] = struct.unpack(">II", header[16:])
            elif ext in (".jpg", ".jpeg"):
                item["width"], item["height"] = jpeg_size(path)
            elif ext == ".webp":
                item["width"], item["height"] = webp_size(path)
        except (ET.ParseError, ValueError, struct.error) as exc:
            warnings.append(f"{rel}: {exc}")
        items.append(item)
    counts = collections.Counter(i["role"] for i in items)
    if counts["mark-full"] and "mark-full" not in vectors:
        warnings.append("Primary mark has no valid SVG vector source")
    return {"$spec": "brand-spine-dam/3.0", "root": str(base), "total_assets": len(items),
            "by_role": dict(counts), "warnings": warnings, "items": items,
            "licenses": {k: ledger.get(k, "") for k in ("marks", "content", "fonts", "code_tokens")}}
