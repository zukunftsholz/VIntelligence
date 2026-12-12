"""Capture local HTML specimens in a real browser (PNG viewport or @page PDF)."""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

if __package__:
    from .dam import manifest
else:
    from dam import manifest


def find_browser():
    override = os.environ.get("SPINE_BROWSER", "").strip()
    if override and Path(override).is_file():
        return override
    candidates = [
        Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"),
        Path("C:/Program Files/Microsoft/Edge/Application/msedge.exe"),
        Path("C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"),
        Path("C:/Program Files/Google/Chrome/Application/chrome.exe"),
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
        Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
    ]
    for path in candidates:
        if path.is_file():
            return str(path)
    for name in ("msedge", "chrome", "chromium", "google-chrome", "chromium-browser"):
        binary = shutil.which(name)
        if binary:
            return binary
    return None


def targets(target_path):
    path = Path(target_path)
    priority = ["deck-specimen.html", "publication-specimen.html", "brand-book.html", "compare.html"]
    paths = list(path.iterdir()) if path.is_dir() else [path]
    files = [p for p in paths if p.is_file() and p.suffix.lower() == ".html"]
    if not files:
        raise ValueError("No HTML specimens found")
    return sorted(files, key=lambda p: (priority.index(p.name) if p.name in priority else len(priority), p.name))


def build_browser_args(browser, src_path, dest_path, profile_dir, width=1280, height=720,
                       print_pdf=False, color_scheme=None, reduced_motion=False):
    args = [
        browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--no-first-run", "--disable-background-networking", f"--user-data-dir={profile_dir}",
        f"--window-size={width},{height}",
    ]
    if color_scheme == "dark":
        args.append("--force-dark-mode")
    if reduced_motion:
        args.append("--force-prefers-reduced-motion")
    if print_pdf:
        args.extend(["--no-pdf-header-footer", f"--print-to-pdf={Path(dest_path).resolve()}"])
    else:
        args.append(f"--screenshot={Path(dest_path).resolve()}")
    args.append(Path(src_path).resolve().as_uri())
    return args


def capture_snapshots(target_path, out_dir, width=1280, height=720,
                      print_pdf=False, color_scheme=None, reduced_motion=False):
    files = targets(target_path)
    browser = find_browser()
    if not browser:
        raise ValueError("No browser available; screenshots not verified")
    backend = "edge_headless" if "edge" in Path(browser).name.lower() else "chrome_headless"
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=False)
    ext = ".pdf" if print_pdf else ".png"
    magic = b"%PDF-" if print_pdf else b"\x89PNG\r\n\x1a\n"
    images = []
    for path in files:
        dest = out / (path.stem + ext)
        with tempfile.TemporaryDirectory() as temp:
            cmd = build_browser_args(
                browser, path, dest, f"{temp}/profile",
                width=width, height=height, print_pdf=print_pdf,
                color_scheme=color_scheme, reduced_motion=reduced_motion,
            )
            try:
                subprocess.run(cmd, check=True, timeout=25,
                               stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except subprocess.SubprocessError as exc:
                raise ValueError(f"Browser capture failed: {path}") from exc
        with dest.open("rb") as stream:
            if stream.read(len(magic)) != magic:
                raise ValueError(f"Invalid capture output: {path}")
        images.append(dict(
            source=str(path), path=dest.name, bytes=dest.stat().st_size,
            viewport=f"{width}x{height}", mode="pdf" if print_pdf else "png",
            color_scheme=color_scheme or "light", reduced_motion=bool(reduced_motion),
            backend=backend,
        ))
    return manifest(out / "snapshots.json", dict(
        backend=backend, viewport=f"{width}x{height}",
        mode="pdf" if print_pdf else "png", color_scheme=color_scheme or "light",
        reduced_motion=bool(reduced_motion), snapshots=images,
    ))
