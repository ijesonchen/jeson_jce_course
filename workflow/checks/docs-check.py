#!/usr/bin/env python3
"""Cross-platform baseline checks for the course repository."""

from __future__ import annotations

import sys
from pathlib import Path


INTERNAL_REQUIRED_PATHS = [
    "README.md",
    "PROJECT_CONTEXT.md",
    "AGENTS.md",
    "COURSE_STATUS.md",
    "CHANGELOG.md",
    "DOCUMENTATION_MAP.md",
    "docs/00-Course-Overview.md",
    "docs/01-Blueprint.md",
    "workflow/Authoring-Guide.md",
    "workflow/" + "MAINTAINER" + "_HANDOVER.md",
    "workflow/PROJECT_WORKFLOW.md",
    "workflow/" + "change-template.md",
    "workflow/" + "OWNERS.md",
]

PUBLIC_REQUIRED_PATHS = [
    "README.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "OPEN_PILOT.md",
    "PILOT_USE_GUIDE.md",
    "FEEDBACK.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "DOCUMENTATION_MAP.md",
    "PROJECT_CONTEXT.md",
    "COURSE_STATUS.md",
    "AGENTS.md",
    "docs/00-Course-Overview.md",
    "docs/01-Blueprint.md",
    "docs/03-Hardware-Kit.md",
    "docs/04-ESP32-Arduino-IDE-Quickstart.md",
    "docs/05-Teacher-Trial-Guide.md",
    "journeys",
    "missions",
    "lessons",
    "references/teacher-artifacts",
    "trial-packages/v0.5-open-pilot/README.md",
    "workflow/README.md",
    "workflow/Authoring-Guide.md",
    "workflow/PROJECT_WORKFLOW.md",
    "workflow/public-export-manifest.txt",
    "workflow/checks/docs-check.py",
    "reviews/README.md",
    "reviews/REVIEW_LOG.md",
]

FROZEN_CHECKS = [
    "Markdown",
    "ESP32",
    "PC",
    "Raspberry Pi",
    "Journey",
]

FORBIDDEN_PATHS = [
    "DOCS.md",
    "docs/COURSE_INTRO.md",
    "docs/INDEX.md",
    "docs/archive",
]

PUBLIC_FORBIDDEN_PATHS = [
    "workflow/" + "MAINTAINER" + "_HANDOVER.md",
    "workflow/" + "OWNERS.md",
    "workflow/" + "change-template.md",
    "workflow/" + "hooks",
    "reviews/2026-07-02-all-missions-review-summary.md",
    "reviews/2026-07-02-hardware-mission-migration-summary.md",
    "reviews/2026-07-03-lesson-expansion-gate-summary.md",
    "reviews/2026-07-03-parallel-lesson-expansion-charter-summary.md",
    "reviews/2026-07-04-batch5-integration-summary.md",
    "reviews/2026-07-04-course-docs-review-cleanup-summary.md",
    "reviews/2026-07-04-doc-structure-hw-audit-summary.md",
    "reviews/2026-07-04-ex-lesson-integration-summary.md",
]

FORBIDDEN_TOKENS = [
    "DOCS.md",
    "docs/COURSE_INTRO",
    "COURSE_INTRO",
    "docs/INDEX",
    "docs/archive",
    "v0.3_review",
    "v0.5-Pilot-Readiness",
]

PUBLIC_FORBIDDEN_TOKENS = [
    "code" + ".byted",
    "/" + "root/dev",
    "c:" + "\\data\\repo_root",
    "当前资料目录" + "\\workspace",
    "BEGIN " + "PRIVATE KEY",
    "BEGIN RSA " + "PRIVATE KEY",
    "A" + "KIA",
    "agent" + "/",
    "workflow/" + "PUBLIC" + "_RELEASE" + "_GUIDE.md",
    "export" + "-public-snapshot.sh",
    "import" + "-github-pr.sh",
    "origin" + "/master",
    "git fetch " + "origin",
    "git " + "re" + "base " + "origin" + "/master",
]


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def iter_markdown_files(repo_root: Path) -> list[Path]:
    markdown_files: list[Path] = []
    for path in repo_root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        if path.is_file():
            markdown_files.append(path)
    return markdown_files


def iter_public_scan_files(repo_root: Path) -> list[Path]:
    scan_files: list[Path] = []
    suffixes = {".md", ".txt", ".py", ".sh", ".ps1", ".ino"}
    for path in repo_root.rglob("*"):
        if ".git" in path.parts:
            continue
        if not path.is_file():
            continue
        if path.name == "LICENSE" or path.suffix in suffixes:
            scan_files.append(path)
    return scan_files


def parse_manifest_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None

    if "=>" in stripped:
        source, destination = stripped.split("=>", 1)
        return source.strip(), destination.strip()

    return stripped, stripped


def path_matches(path: str, exact_paths: set[str], dir_prefixes: set[str]) -> bool:
    if path in exact_paths:
        return True
    return any(path.startswith(prefix) for prefix in dir_prefixes)


def check_public_manifest(repo_root: Path) -> None:
    manifest_path = repo_root / "workflow/public-export-manifest.txt"
    if not manifest_path.exists():
        fail("Missing public export manifest: workflow/public-export-manifest.txt")

    exact_paths = {".public-export-root"}
    dir_prefixes: set[str] = set()
    manifest_issues: list[str] = []

    for raw_line in manifest_path.read_text(encoding="utf-8").splitlines():
        parsed = parse_manifest_line(raw_line)
        if parsed is None:
            continue

        source, destination = parsed
        for value, label in [(source, "source"), (destination, "destination")]:
            if not value:
                manifest_issues.append(f"empty {label}: {raw_line}")
            if value.startswith("/") or "/../" in f"/{value}/":
                manifest_issues.append(f"unsafe {label}: {value}")
            for forbidden in PUBLIC_FORBIDDEN_PATHS:
                if value == forbidden or value.startswith(f"{forbidden.rstrip('/')}/"):
                    manifest_issues.append(
                        f"manifest includes internal-only {label}: {value}"
                    )

        destination_path = destination.rstrip("/")
        if raw_line.strip().endswith("/"):
            dir_prefixes.add(f"{destination_path}/")
        elif (repo_root / destination_path).is_dir():
            dir_prefixes.add(f"{destination_path}/")
        else:
            exact_paths.add(destination_path)

    if manifest_issues:
        fail("Public manifest check failed:\n- " + "\n- ".join(manifest_issues))

    unexpected: list[str] = []
    for path in repo_root.rglob("*"):
        if ".git" in path.parts:
            continue
        if not path.is_file():
            continue

        relative_path = str(path.relative_to(repo_root))
        if not path_matches(relative_path, exact_paths, dir_prefixes):
            unexpected.append(relative_path)

    if unexpected:
        fail(
            "Public export contains files outside manifest destinations:\n- "
            + "\n- ".join(sorted(unexpected))
        )


def main() -> int:
    public_mode = False
    args = sys.argv[1:]
    if args == ["--public"]:
        public_mode = True
    elif args:
        fail("Usage: docs-check.py [--public]")

    repo_root = Path(__file__).resolve().parents[2]
    mode = "public" if public_mode else "internal"
    print(f"[docs-check] repo root: {repo_root}")
    print(f"[docs-check] mode: {mode}")

    required_paths = PUBLIC_REQUIRED_PATHS if public_mode else INTERNAL_REQUIRED_PATHS
    missing = [path for path in required_paths if not (repo_root / path).exists()]
    if missing:
        fail("Missing required files:\n- " + "\n- ".join(missing))

    forbidden_paths = list(FORBIDDEN_PATHS)
    if public_mode:
        forbidden_paths.extend(PUBLIC_FORBIDDEN_PATHS)

    forbidden_existing = [
        path for path in forbidden_paths if (repo_root / path).exists()
    ]
    if forbidden_existing:
        fail(
            "Forbidden legacy paths still exist:\n- "
            + "\n- ".join(forbidden_existing)
        )

    docs_children = [path for path in (repo_root / "docs").iterdir()]
    docs_subdirs = [path for path in docs_children if path.is_dir()]
    if docs_subdirs:
        fail(
            "docs/ must stay flat; remove nested directories:\n- "
            + "\n- ".join(str(path.relative_to(repo_root)) for path in docs_subdirs)
        )

    markdown_files = iter_markdown_files(repo_root)
    if not markdown_files:
        fail("No Markdown files found in repository.")

    heading_issues: list[str] = []
    for path in markdown_files:
        content = path.read_text(encoding="utf-8").splitlines()
        if not content:
            heading_issues.append(f"Empty file: {path}")
            continue

        if not any(line.startswith("# ") for line in content):
            heading_issues.append(f"Missing H1 heading: {path}")

    if heading_issues:
        fail("Markdown heading check failed:\n- " + "\n- ".join(heading_issues))

    token_issues: list[str] = []
    for path in markdown_files:
        relative_path = str(path.relative_to(repo_root))
        if relative_path == "reviews/2026-07-04-doc-content-review-retention-summary.md":
            continue
        content = path.read_text(encoding="utf-8")
        for token in FORBIDDEN_TOKENS:
            if token in content:
                token_issues.append(f"{relative_path}: legacy token {token}")

    if token_issues:
        fail("Legacy path/token check failed:\n- " + "\n- ".join(token_issues))

    if public_mode:
        check_public_manifest(repo_root)

        public_token_issues: list[str] = []
        for path in iter_public_scan_files(repo_root):
            relative_path = str(path.relative_to(repo_root))
            if relative_path == "workflow/checks/docs-check.py":
                continue
            content = path.read_text(encoding="utf-8", errors="ignore")
            for token in PUBLIC_FORBIDDEN_TOKENS:
                if token in content:
                    public_token_issues.append(
                        f"{relative_path}: public forbidden token {token}"
                    )

        if public_token_issues:
            fail(
                "Public sensitive token check failed:\n- "
                + "\n- ".join(public_token_issues)
            )

    project_context = (repo_root / "PROJECT_CONTEXT.md").read_text(encoding="utf-8")
    frozen_missing = [item for item in FROZEN_CHECKS if item not in project_context]
    if frozen_missing:
        fail(
            "PROJECT_CONTEXT.md is missing frozen decisions:\n- "
            + "\n- ".join(frozen_missing)
        )

    print("[docs-check] All baseline checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
