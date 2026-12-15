"""MkDocs hooks for the Lamport documentation site at zenedgex.in/lamport/docs/.

The site is built by ``build.py`` from a checkout of github.com/inferphysics/lamport (the
``LAMPORT_SRC`` environment variable): Lamport's own ``docs/`` plus this folder's ``pages/``.

- **Generated pages**, built from the repository on every build, so they can't drift:
  ``reference/cli.md`` from the argparse definitions (``lamport.cli.build_parser``),
  ``hardware/*.md`` from ``machines/*.yaml`` (every figure with its source and confidence) and
  ``calibrations/public/index.json``, and ``community/*.md`` from the root ``HACKATHON.md``,
  ``CONTRIBUTING.md`` and ``CHANGELOG.md``.
- **Links that leave ``docs/``** (to ``experiments/``, ``machines/``, the README, ...) are
  rewritten to the file on GitHub, since the site only holds ``docs/``.
"""

from __future__ import annotations

import json
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from mkdocs.structure.files import File, Files

ROOT = Path(os.environ["LAMPORT_SRC"]).resolve()  # the Lamport checkout
DOCS = ROOT / "docs"  # links resolve as if every page sat in Lamport's docs/
GITHUB = "https://github.com/inferphysics/lamport"
REF = os.environ.get("LAMPORT_DOCS_REF", "main")

_LINK = re.compile(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
_COMMUNITY = {
    "community/hackathon.md": "HACKATHON.md",
    "community/contributing.md": "CONTRIBUTING.md",
    "community/changelog.md": "CHANGELOG.md",
}


def _rewrite(markdown: str, src_dir: Path, page_dir: str) -> str:
    """Rewrite relative links: inside ``docs/`` relative to ``page_dir`` (the page's directory
    in the site), anything else to GitHub. ``src_dir`` is where the source file really sits."""

    def fix(m: re.Match[str]) -> str:
        target = m.group(2)
        if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^/", target):
            return m.group(0)
        path, _, anchor = target.partition("#")
        if not path:
            return m.group(0)
        full = (src_dir / path).resolve()
        frag = f"#{anchor}" if anchor else ""
        try:
            in_docs = full.relative_to(DOCS).as_posix()
        except ValueError:
            in_docs = None
        if in_docs is not None and (full.suffix == ".md" or (full / "index.md").exists()):
            rel = posixpath.relpath(in_docs, page_dir or ".")
            return f"{m.group(1)}{rel}{frag}{m.group(3)}"
        try:
            repo = full.relative_to(ROOT).as_posix()
        except ValueError:
            return m.group(0)
        kind = "tree" if full.is_dir() else "blob"
        return f"{m.group(1)}{GITHUB}/{kind}/{REF}/{repo}{frag}{m.group(3)}"

    out, fence = [], False
    for line in markdown.splitlines(keepends=True):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        out.append(line if fence else _LINK.sub(fix, line))
    return "".join(out)


_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")


def _lists(markdown: str) -> str:
    """Blank line before a list that follows a paragraph line: GitHub renders such lists,
    Python-Markdown runs them into the paragraph."""
    out: list[str] = []
    fence = False
    for line in markdown.splitlines(keepends=True):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        elif not fence and _ITEM.match(line) and out:
            prev = out[-1]
            if (
                prev.strip()
                and not _ITEM.match(prev)
                and not prev.startswith((" ", "\t", "|", ">"))
            ):
                out.append("\n")
        out.append(line)
    return "".join(out)


PAGES = Path(__file__).resolve().parent / "pages"  # this site's own pages (website repo)
SITE_REPO = "https://github.com/zenedgex/codesign-engine"


def _edit_url(src: str) -> str | None:
    """Where a page's source is: this site's pages/, Lamport's docs/, a root file, or none."""
    if src in _COMMUNITY:
        return f"{GITHUB}/edit/main/{_COMMUNITY[src]}"
    if src.startswith(("reference/cli", "hardware/")):
        return None
    if (PAGES / src).exists():
        return f"{SITE_REPO}/edit/main/lamport/docs-src/pages/{src}"
    return f"{GITHUB}/edit/main/docs/{src}"


def on_page_markdown(markdown: str, page: Any, **_: Any) -> str:
    src = page.file.src_uri
    page.edit_url = _edit_url(src)
    if src in _COMMUNITY or src.startswith(("reference/cli", "hardware/")):
        return _lists(markdown)  # generated with links already resolved
    return _lists(_rewrite(markdown, (DOCS / src).parent, posixpath.dirname(src)))


# --- Generated pages -------------------------------------------------------------------------


def _help(*args: str) -> str:
    env = {**os.environ, "COLUMNS": "100"}
    cmd = [sys.executable, "-m", "lamport.cli", *args, "--help"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True, env=env, cwd=ROOT)
    return out.stdout.rstrip()


def _cli() -> str:
    top = _help()
    m = re.search(r"\{([a-z,-]+)\}", top)
    if m is None:
        raise RuntimeError("lamport --help: no command list")
    names = sorted(m.group(1).split(","))
    helps: dict[str, str] = {}
    current = ""
    for line in top.splitlines():
        hit = re.match(r"^    ([a-z-]+)\s{2,}(.*)$", line)
        if hit and hit.group(1) in names:
            current = hit.group(1)
            helps[current] = hit.group(2).strip()
        elif current and re.match(r"^\s{20,}\S", line):
            helps[current] += " " + line.strip()
        else:
            current = ""
    lines = [
        "# Command-line reference",
        "",
        "Generated from `lamport --help` on every build of this site, so it matches the code. "
        "Each command's options follow; `lamport <command> --help` prints the same.",
        "",
        "| Command | What it does |",
        "|---|---|",
    ]
    for name in names:
        text = helps.get(name, "").replace("|", "\\|")
        lines.append(f"| [`{name}`](#{name}) | {text} |")
    for name in names:
        lines += ["", f"## `{name}`", "", "```text", _help(name), "```"]
    return "\n".join(lines) + "\n"


def _qty(v: float, unit: str) -> str:
    for scale, prefix in ((1e15, "P"), (1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k")):
        if abs(v) >= scale:
            return f"{v / scale:.4g} {prefix}{unit}"
    return f"{v:.4g} {unit}"


def _src(s: Any) -> str:
    if not isinstance(s, dict):
        return str(s or "")
    return f"{s.get('ref', '')} · *{s.get('confidence', '?')}*"


def _machine_page(path: Path, cal: dict[str, Any]) -> tuple[str, str]:
    from lamport import machine  # noqa: PLC0415

    d = machine.load(path).data
    name = d["name"]
    dev = d["device"]
    rows = [
        "| Figure | Value | Source · confidence |",
        "|---|---|---|",
    ]
    for p in dev.get("paths", []):
        val = _qty(p["read_bytes_per_s"], "B/s")
        rows.append(f"| Path `{p['id']}` read | {val} | {_src(p.get('source'))} |")
    for t in dev.get("tiers", []):
        what = f"Tier `{t['name']}` ({t['kind']}) capacity"
        rows.append(f"| {what} | {_qty(t['capacity_bytes'], 'B')} | {_src(t.get('source'))} |")
    comp = dev.get("compute", {})
    peaks = ", ".join(
        f"{k} {_qty(v, 'FLOP/s')}" for k, v in comp.get("peak_flops_per_s", {}).items()
    )
    if peaks:
        rows.append(f"| Peak compute per device | {peaks} | {_src(comp.get('source'))} |")
    for lv in d.get("topology", []):
        what = f"Link at `{lv['level']}` ({lv['devices']} units)"
        val = f"{_qty(lv['bytes_per_s'], 'B/s')}, {lv.get('hop_ns', 0) / 1e3:.3g} µs per hop"
        rows.append(f"| {what} | {val} | {_src(lv.get('source'))} |")
    confs = []

    def walk(o: Any) -> None:
        if isinstance(o, dict):
            if "confidence" in o:
                confs.append(o["confidence"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(d)
    counts = ", ".join(f"{c}: {confs.count(c)}" for c in sorted(set(confs)))
    calib = [k for k in cal if k.split(".")[0] == name]
    lines = [
        f"# {name}",
        "",
        d.get("description", ""),
        "",
        f"- **Devices:** {d['device_count']} · **cost model:** `{d.get('cost_kind', '')}` · "
        f"**HAL level:** {d.get('capabilities', {}).get('hal_level', 0)}",
        f"- **Figures by confidence:** {counts}",
    ]
    if calib:
        for k in calib:
            e = cal[k]
            lines.append(
                f"- **Public calibration `{k}`:** held-out TPOT error {e['held_out_run']:.0%} by "
                f"run, {e['held_out_model']:.0%} on a held-out model "
                f"([accuracy](../accuracy.md#public-calibrations-measured-held-out-accuracy))"
            )
    else:
        lines.append("- **Public calibration:** none yet; predictions are uncalibrated.")
    lines += [
        "",
        f"Machine file: [`machines/{path.name}`]({GITHUB}/blob/{REF}/machines/{path.name})",
        "",
        "```sh",
        f"lamport plan --model models/llama-3.1-8b --machine machines/{path.name} \\",
        "  --concurrency 8 --context 4096",
        "```",
        "",
        "## Figures and their sources",
        "",
        *rows,
    ]
    if d.get("vendor_rules"):
        lines += ["", "## Vendor rules", ""]
        lines += [f"- {r['rule']} ({r.get('source', '')})" for r in d["vendor_rules"]]
    return name, "\n".join(lines) + "\n"


def _hardware() -> dict[str, str]:
    idx = ROOT / "calibrations" / "public" / "index.json"
    cal = json.loads(idx.read_text(encoding="utf-8")) if idx.exists() else {}
    pages: dict[str, str] = {}
    table = ["| Machine | Description | Calibrated |", "|---|---|---|"]
    for path in sorted((ROOT / "machines").glob("*.yaml")):
        name, text = _machine_page(path, cal)
        pages[f"hardware/{name}.md"] = text
        desc = text.splitlines()[2]
        has = "yes" if any(k.split(".")[0] == name for k in cal) else "no"
        table.append(f"| [{name}]({name}.md) | {desc} | {has} |")
    pages["hardware/index.md"] = (
        "\n".join(
            [
                "# Supported hardware",
                "",
                "Every machine Lamport ships, generated from `machines/*.yaml`. Each figure "
                "carries its source and a confidence label (measured, vendor_doc, vendor_claim, "
                "paper, estimate, assumed). Machines with a public calibration have measured "
                "held-out accuracy; the rest are uncalibrated. To add hardware, see the "
                "[machine file format](../design/machine-file.md).",
                "",
                *table,
            ]
        )
        + "\n"
    )
    return pages


def on_files(files: Files, config: Any) -> Files:
    pages = {"reference/cli.md": _cli(), **_hardware()}
    for dest, src in _COMMUNITY.items():
        text = (ROOT / src).read_text(encoding="utf-8")
        pages[dest] = _rewrite(text, ROOT, posixpath.dirname(dest))
    for uri, content in pages.items():
        files.append(File.generated(config, uri, content=content))
    return files
