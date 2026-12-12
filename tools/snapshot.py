"""Capture the initial viewport of local HTML in a real browser."""
import shutil
import subprocess
import tempfile
from pathlib import Path

if __package__:
    from .dam import manifest
else:
    from dam import manifest


def find_browser():
    for folder in ('C:/Program Files (x86)', 'C:/Program Files'):
        for binary in ('Microsoft/Edge/Application/msedge.exe', 'Google/Chrome/Application/chrome.exe'):
            path = Path(folder) / binary
            if path.is_file():
                return str(path)
    for name in ('msedge', 'chrome', 'chromium', 'google-chrome', 'chromium-browser'):
        binary = shutil.which(name)
        if binary:
            return binary


def targets(target_path):
    path = Path(target_path)
    priority = ['deck-specimen.html', 'publication-specimen.html', 'brand-book.html', 'compare.html']
    paths = list(path.iterdir()) if path.is_dir() else [path]
    files = [p for p in paths if p.is_file() and p.suffix.lower() == '.html']
    if not files:
        raise ValueError('No HTML specimens found')
    return sorted(files, key=lambda p: (priority.index(p.name) if p.name in priority else len(priority), p.name))


def capture_snapshots(target_path, out_dir, width=1280, height=720):
    files = targets(target_path)
    browser = find_browser()
    if not browser:
        raise ValueError('No browser available; screenshots not verified')
    backend = 'edge_headless' if 'msedge' in Path(browser).name.lower() else 'chrome_headless'
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=False)
    images = []
    for path in files:
        dest = out / (path.stem + '.png')
        with tempfile.TemporaryDirectory() as temp:
            try:
                subprocess.run([browser, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                                '--no-first-run', '--disable-background-networking', f'--user-data-dir={temp}/profile',
                                f'--window-size={width},{height}', f'--screenshot={dest.resolve()}', path.resolve().as_uri()],
                               check=True, timeout=25, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except subprocess.SubprocessError as exc:
                raise ValueError(f'Browser capture failed: {path}') from exc
        with dest.open('rb') as stream:
            if stream.read(8) != b'\x89PNG\r\n\x1a\n':
                raise ValueError(f'Invalid screenshot: {path}')
        images.append(dict(source=str(path), path=dest.name, bytes=dest.stat().st_size, backend=backend))
    return manifest(out / 'snapshots.json', dict(backend=backend, snapshots=images))
