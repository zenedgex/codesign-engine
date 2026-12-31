"""Print each research paper page to PDF with headless Chrome (or Edge), using the site's print
styles. Run after tools/build_site.py:

    python -X utf8 tools/build_pdfs.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_site import PAPER_ORDER, SITE  # noqa: E402

BROWSERS = [
    shutil.which("chrome"), shutil.which("google-chrome"), shutil.which("msedge"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def main() -> int:
    browser = next((b for b in BROWSERS if b and Path(b).exists()), None)
    if browser is None:
        print("no Chrome or Edge found", file=sys.stderr)
        return 1
    for slug in PAPER_ORDER:
        page = SITE / "research" / slug / "index.html"
        if not page.exists():
            continue
        pdf = page.with_name(f"{slug}.pdf")
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=8000", f"--print-to-pdf={pdf}", page.as_uri()],
                       check=True, capture_output=True, timeout=180)
        print(f"{pdf.relative_to(SITE)}: {pdf.stat().st_size // 1024} KiB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
