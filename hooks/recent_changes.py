"""Hook MkDocs: genera l'elenco delle pagine modificate di recente.

Sostituisce il segnaposto <!-- recent-changes --> con un elenco costruito
dalla cronologia git (stessa fonte di date usata dal feed RSS).

Le pagine sotto NotListed/ sono escluse, coerentemente con il feed.
"""

import posixpath
import subprocess
from pathlib import Path

MARKER = "<!-- recent-changes -->"
EXCLUDE_PREFIXES = ("NotListed/",)
LIMIT = 15

_cache = None


def _git_last_modified(repo_root: Path, docs_dirname: str) -> dict:
    """Mappa src_uri -> data ISO dell'ultimo commit che ha toccato il file."""
    try:
        out = subprocess.run(
            ["git", "-c", "core.quotepath=false", "log", "--date-order",
             "--pretty=format:__C__%cI", "--name-only", "--", docs_dirname],
            cwd=repo_root, capture_output=True, text=True,
            encoding="utf-8", check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return {}

    dates, current = {}, None
    prefix = docs_dirname.replace("\\", "/") + "/"
    for line in out.splitlines():
        if line.startswith("__C__"):
            current = line[len("__C__"):]
        elif line.strip() and current:
            path = line.strip().replace("\\", "/")
            if path.startswith(prefix):
                src_uri = path[len(prefix):]
                # git log e' ordinato dal piu' recente: la prima vittoria vale
                dates.setdefault(src_uri, current)
    return dates


def _title_for(abs_path: Path, src_uri: str) -> str:
    """Primo titolo H1 del file, altrimenti il nome del file."""
    try:
        with abs_path.open(encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        pass
    return Path(src_uri).stem


def on_page_markdown(markdown, page, config, files, **kwargs):
    global _cache
    if MARKER not in markdown:
        return markdown

    docs_dir = Path(config["docs_dir"])
    repo_root = docs_dir.parent
    if _cache is None:
        _cache = _git_last_modified(repo_root, docs_dir.name)

    rows = []
    for f in files.documentation_pages():
        src_uri = f.src_uri.replace("\\", "/")
        if src_uri.startswith(EXCLUDE_PREFIXES) or src_uri == page.file.src_uri:
            continue
        stamp = _cache.get(src_uri)
        if stamp:
            rows.append((stamp, src_uri, Path(f.abs_src_path)))

    rows.sort(reverse=True)

    if not rows:
        return markdown.replace(
            MARKER,
            "!!! info\n    Nessuna modifica registrata nella cronologia git.",
        )

    lines = []
    for stamp, src_uri, abs_path in rows[:LIMIT]:
        day = stamp[:10]
        section = src_uri.split("/")[0] if "/" in src_uri else ""
        title = _title_for(abs_path, src_uri)
        label = f"{section} — {title}" if section else title
        # link relativo alla pagina che ospita l'elenco (non serve autolinks)
        here = posixpath.dirname(page.file.src_uri.replace("\\", "/"))
        href = posixpath.relpath(src_uri, here or ".")
        lines.append(f"- **{day}** · [{label}](<{href}>)")

    return markdown.replace(MARKER, "\n".join(lines))
