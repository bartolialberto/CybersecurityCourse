"""MkDocs hook: build the list of recently updated pages.

Replaces the <!-- recent-changes --> placeholder with a list derived from the
git history, which is the same source of dates used by the RSS feed.

To keep a folder out of the list, add its path prefix to EXCLUDE_PREFIXES
(the RSS feed has its own setting, 'match_path' in mkdocs.yml).
"""

import posixpath
import subprocess
from pathlib import Path

MARKER = "<!-- recent-changes -->"
EXCLUDE_PREFIXES = ()
LIMIT = 15

_cache = None


def _git_last_modified(repo_root: Path, docs_dirname: str) -> dict:
    """Map src_uri -> ISO date of the last commit touching that file."""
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
                # git log is newest first: the first hit is the latest change
                dates.setdefault(path[len(prefix):], current)
    return dates


def _title_for(abs_path: Path, src_uri: str) -> str:
    """First heading of the file, at any level, falling back to the file name.

    Several pages open with '##' rather than '#', and index.md has no level-1
    heading at all, so restricting this to H1 would label them by file name.
    """
    try:
        with abs_path.open(encoding="utf-8") as fh:
            for line in fh:
                stripped = line.lstrip("#")
                level = len(line) - len(stripped)
                if 1 <= level <= 6 and stripped.startswith(" "):
                    return stripped.strip()
    except OSError:
        pass
    return Path(src_uri).stem


def on_page_markdown(markdown, page, config, files, **kwargs):
    global _cache
    if MARKER not in markdown:
        return markdown

    docs_dir = Path(config["docs_dir"])
    if _cache is None:
        _cache = _git_last_modified(docs_dir.parent, docs_dir.name)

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
            MARKER, "_No changes recorded in the revision history yet._"
        )

    lines = []
    for stamp, src_uri, abs_path in rows[:LIMIT]:
        section = src_uri.split("/")[0] if "/" in src_uri else ""
        title = _title_for(abs_path, src_uri)
        label = f"{section} — {title}" if section else title
        # link relative to the page that hosts the list (no autolinks needed)
        here = posixpath.dirname(page.file.src_uri.replace("\\", "/"))
        href = posixpath.relpath(src_uri, here or ".")
        lines.append(f"- **{stamp[:10]}** · [{label}](<{href}>)")

    return markdown.replace(MARKER, "\n".join(lines))
