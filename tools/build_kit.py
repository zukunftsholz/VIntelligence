"""Copy a reviewed public edition without rewriting its contents."""
import argparse
import base64
import html
import mimetypes
import re
import shutil
import tempfile
from pathlib import Path


CORE = ("deck-specimen.html", "publication-specimen.html", "brand-book.html",
        "DESIGN.md", "tokens.css", "tokens.dtcg.json", "docs-theme-starter.css")
MOTION = ("motion-specimen.html", "motion.tokens.css")
INLINE_IMG_EXTS = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg",
                   ".jpeg": "image/jpeg", ".webp": "image/webp"}
MAX_INLINE_BYTES = 262144


def package(source, output, with_motion=False):
    if Path(source).is_symlink() or Path(output).is_symlink():
        raise ValueError("Use real directories for the edition and destination")
    src, out = Path(source).resolve(), Path(output).resolve()
    if not src.is_dir():
        raise ValueError("Expected an authored edition directory, not brand.json. See skills/brand-spine/SKILL.md")
    if src == out or src in out.parents or out.exists():
        raise ValueError("Choose a new output directory outside the edition")
    for name in CORE + (MOTION if with_motion else ()):
        if not (src / name).is_file() or not (src / name).stat().st_size:
            raise ValueError("Missing or empty delivery file: " + name)
    files = []
    for path in sorted(src.rglob("*")):
        rel = path.relative_to(src)
        if (path.is_symlink() or src not in path.resolve().parents or path.name.startswith(".")
                or path.name.lower().startswith(("handoff.md", "quarantined-"))):
            raise ValueError("Keep private files and links outside the public edition: " + str(rel))
        if path.is_file():
            if path.name.lower() in MOTION and (not with_motion or rel.parent != Path(".")):
                raise ValueError("Motion files require --with-motion and must be paired at the edition root")
            files.append(rel)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as temp:
        stage = Path(temp) / "edition"
        for rel in files:
            (stage / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src / rel, stage / rel)
        stage.rename(out)
    return [src / rel for rel in files], [out / rel for rel in files]


def _inline_local_images(raw_html, base_dir):
    base = Path(base_dir).resolve()

    def repl(match):
        attr, quote, ref = match.group(1), match.group(2), match.group(3).strip()
        if not ref or ref.startswith(("data:", "http://", "https://", "#", "//")):
            return match.group(0)
        cand = (base / ref).resolve()
        ext = cand.suffix.lower()
        if (ext not in INLINE_IMG_EXTS or not cand.is_file() or cand.is_symlink()
                or (base != cand.parent and base not in cand.parents)
                or cand.stat().st_size > MAX_INLINE_BYTES):
            return match.group(0)
        mime = INLINE_IMG_EXTS.get(ext) or mimetypes.guess_type(str(cand))[0] or "application/octet-stream"
        encoded = base64.b64encode(cand.read_bytes()).decode("ascii")
        return f"{attr}={quote}data:{mime};base64,{encoded}{quote}"

    return re.sub(r'(\bsrc)\s*=\s*(["\'])([^"\']+)\2', repl, raw_html, flags=re.I)


def compare(a, b, output):
    panels = []
    for label, path in zip("AB", map(Path, (a, b))):
        if path.suffix.lower() not in (".html", ".htm"):
            raise ValueError("Compare two self-contained HTML works")
        title = label + " · " + html.escape(path.name)
        inlined = _inline_local_images(path.read_text(encoding="utf-8-sig"), path.parent)
        content = html.escape(inlined)
        panels.append(f'<section><h2>{title}</h2><iframe title="{title}" sandbox srcdoc="{content}"></iframe></section>')
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        stream.write('''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; frame-src 'self'">
<title>静态作品对照</title><style>body{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px}
h2{font:1rem sans-serif;margin:.5rem;overflow-wrap:anywhere}iframe{border:0;width:100%;height:90vh}
@media(max-width:48rem){body{grid-template-columns:100%}iframe{height:42vh}}</style>''' + "".join(panels) + "</html>")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition")
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("--with-motion", action="store_true")
    args = parser.parse_args()
    try:
        _, paths = package(args.edition, args.output, args.with_motion)
        print(f"Copied {len(paths)} files to {args.output}")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
