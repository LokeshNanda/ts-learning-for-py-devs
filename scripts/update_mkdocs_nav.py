#!/usr/bin/env python3
"""
Sync markdown files into docs/ and update MkDocs nav.
Run from repo root. Adds new curriculum days to the nav automatically.

Excludes Cursor-related content: rules/, comparisons/, templates/ are
not copied to docs/ and not included in the nav (they are in .gitignore
and should not appear in the published site).
"""
from pathlib import Path
import re
import shutil
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
CURRICULUM_DIR = REPO_ROOT / "curriculum"
MKDOCS_PATH = REPO_ROOT / "mkdocs.yml"

# Not synced or shown in MkDocs (Cursor-related; see .gitignore)
EXCLUDE_FROM_DOCS = {"rules", "comparisons", "templates", "prompts"}

DAY_PATTERN = re.compile(r"^day_(\d+)_(.+)\.md$", re.IGNORECASE)
H1_PATTERN = re.compile(r"^#\s+(.+)\s*$")


def get_title_from_md(path: Path) -> str:
    """Extract first # heading from markdown file."""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                m = H1_PATTERN.match(line)
                if m:
                    return m.group(1).strip()
    except (OSError, UnicodeDecodeError):
        pass
    return path.stem.replace("_", " ").title()


def copy_and_build_nav() -> list:
    """Copy md files to docs/ and build nav structure. Returns nav list for mkdocs."""
    DOCS_DIR.mkdir(exist_ok=True)

    # Copy README as index
    readme = REPO_ROOT / "README.md"
    if readme.exists():
        shutil.copy2(readme, DOCS_DIR / "index.md")

    nav = [{"Home": "index.md"}]

    # Curriculum: overview, plan, then day_XX in order
    curriculum_docs = DOCS_DIR / "curriculum"
    curriculum_docs.mkdir(exist_ok=True)
    curriculum_nav = []

    if (CURRICULUM_DIR / "overview.md").exists():
        shutil.copy2(CURRICULUM_DIR / "overview.md", curriculum_docs / "overview.md")
        curriculum_nav.append({"Overview": "curriculum/overview.md"})
    if (CURRICULUM_DIR / "plan_30_days.md").exists():
        shutil.copy2(CURRICULUM_DIR / "plan_30_days.md", curriculum_docs / "plan_30_days.md")
        curriculum_nav.append({"Plan": "curriculum/plan_30_days.md"})

    day_files = []
    for path in CURRICULUM_DIR.iterdir():
        if not path.is_file() or path.suffix.lower() != ".md":
            continue
        name = path.name
        if name in ("overview.md", "plan_30_days.md"):
            continue
        m = DAY_PATTERN.match(name)
        if m:
            day_num = int(m.group(1))
            day_files.append((day_num, path))
        else:
            # Other curriculum md (e.g. custom)
            shutil.copy2(path, curriculum_docs / name)
            title = get_title_from_md(path)
            curriculum_nav.append({title: f"curriculum/{name}"})

    for day_num, path in sorted(day_files):
        dest = curriculum_docs / path.name
        shutil.copy2(path, dest)
        title = get_title_from_md(path)
        curriculum_nav.append({title: f"curriculum/{path.name}"})

    if curriculum_nav:
        nav.append({"Curriculum": curriculum_nav})

    # Remove any existing docs/ subdirs that are Cursor-only (so they are not in the build)
    for name in EXCLUDE_FROM_DOCS:
        excluded_dir = DOCS_DIR / name
        if excluded_dir.exists():
            shutil.rmtree(excluded_dir)

    return nav


def update_mkdocs_yml(nav: list) -> None:
    """Read mkdocs.yml, set nav, write back."""
    if not MKDOCS_PATH.exists():
        raise SystemExit("mkdocs.yml not found at repo root")
    with open(MKDOCS_PATH, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    data["nav"] = nav
    with open(MKDOCS_PATH, "w", encoding="utf-8") as f:
        yaml.dump(
            data,
            f,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False,
            default_style="",
            width=1000,
        )
    print("Updated mkdocs.yml nav.")


def main() -> None:
    nav = copy_and_build_nav()
    update_mkdocs_yml(nav)
    print("Docs synced to docs/ and nav generated.")


if __name__ == "__main__":
    main()
