#!/usr/bin/env python3
"""Copy static review-site sources into an already compiled publication root."""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
from pathlib import Path

SERVICE_WORKER = "sw.js"
BUILD_TOKEN = "__REX_BUILD_ID__"
# The source index.html points at dist/ for a server started at the repository root;
# the built copy sits at the publication root, so its base becomes the site root.
PUBLICATION_BASE_META = re.compile(r'(<meta\s+name="rex-publication-base"\s+content=")[^"]*(")')


def _source_files(repo_root: Path) -> list[Path]:
    files = [repo_root / "index.html", repo_root / SERVICE_WORKER]
    for folder in ("css", "js"):
        files.extend(sorted(path for path in (repo_root / folder).rglob("*") if path.is_file()))
    return files


def build_id(repo_root: Path) -> str:
    """Deterministic 12-hex build id over the shell sources the service worker serves."""
    digest = hashlib.sha256()
    for path in _source_files(repo_root):
        digest.update(path.relative_to(repo_root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()[:12]


def _rewrite_index(target: Path) -> None:
    text = target.read_text(encoding="utf-8")
    rewritten, count = PUBLICATION_BASE_META.subn(r"\g<1>\g<2>", text)
    if count != 1:
        raise ValueError("index.html must contain exactly one rex-publication-base meta tag")
    target.write_text(rewritten, encoding="utf-8", newline="")


def _write_service_worker(repo_root: Path, output_root: Path) -> None:
    text = (repo_root / SERVICE_WORKER).read_text(encoding="utf-8")
    if text.count(BUILD_TOKEN) != 1:
        raise ValueError(f"{SERVICE_WORKER} must contain the build token exactly once")
    (output_root / SERVICE_WORKER).write_text(text.replace(BUILD_TOKEN, build_id(repo_root)), encoding="utf-8", newline="")


def build_static_site(repo_root: Path, output_root: Path) -> None:
    repo_root = Path(repo_root).resolve()
    output_root = Path(output_root).resolve()
    if output_root == repo_root:
        raise ValueError("static output must not be inside the repository source root")
    output_root.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "css", "js"):
        source = repo_root / name
        target = output_root / name
        if source.is_dir():
            shutil.copytree(source, target, dirs_exist_ok=True)
        elif source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        else:
            raise FileNotFoundError(source)
    _rewrite_index(output_root / "index.html")
    _write_service_worker(repo_root, output_root)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build static site files into a publication artifact")
    parser.add_argument("--output", type=Path, default=Path("dist"))
    args = parser.parse_args()
    build_static_site(Path(__file__).resolve().parent.parent, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
