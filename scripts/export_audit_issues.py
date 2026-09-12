#!/usr/bin/env python3
"""Export benchmark audit findings from .audit/issues/*.md to GitHub Issues via gh CLI."""
import argparse
import glob
import os
import re
import subprocess
import sys
import time
from pathlib import Path


def get_default_repo() -> str:
    """Extracts default github owner/repo from git remotes."""
    try:
        out = subprocess.check_output(
            ["git", "config", "--get", "remote.origin.url"], text=True
        ).strip()
        match = re.search(r"github\.com[:/]([^/]+/[^/.]+)(?:\.git)?", out)
        if match:
            return match.group(1)
    except Exception:
        pass
    return "bsommers/synth"


def fetch_existing_issue_titles(repo: str) -> set[str]:
    """Retrieves existing open and closed issue titles to prevent duplicates."""
    try:
        res = subprocess.run(
            ["gh", "issue", "list", "--repo", repo, "--state", "all", "--limit", "300", "--json", "title"],
            capture_output=True,
            text=True,
            check=True,
        )
        import json
        data = json.loads(res.stdout)
        return {item["title"].strip() for item in data if "title" in item}
    except Exception:
        return set()


def main():
    parser = argparse.ArgumentParser(
        description="Automatically export audit markdown issues to GitHub Issues."
    )
    parser.add_argument(
        "--repo",
        default=get_default_repo(),
        help="Target GitHub repository (owner/repo). Default: detected from git origin/upstream.",
    )
    parser.add_argument(
        "--issues-dir",
        default=str(Path(__file__).resolve().parent.parent / ".audit" / "issues"),
        help="Directory containing audit markdown files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate issue creation without calling GitHub API.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Delay in seconds between API requests to avoid rate limits.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Create issue even if a duplicate title exists.",
    )
    args = parser.parse_args()

    issues_path = Path(args.issues_dir)
    files = sorted(issues_path.glob("*.md"))
    if not files:
        print(f"No markdown issue files found in {issues_path}")
        sys.exit(1)

    print(f"Target repository: {args.repo}")
    print(f"Discovered {len(files)} audit findings in {issues_path}...")

    existing_titles = set() if args.force else fetch_existing_issue_titles(args.repo)
    if existing_titles:
        print(f"Fetched {len(existing_titles)} existing issue titles for deduplication.")

    created_count = 0
    skipped_count = 0

    for fpath in files:
        text = fpath.read_text(encoding="utf-8").strip()
        if not text:
            continue

        lines = text.splitlines()
        first_line = lines[0].strip()
        title = first_line.lstrip("#").strip()
        body = "\n".join(lines[1:]).strip()

        labels = ["audit"]
        tag_match = re.match(r"^\[(.*?)\]", title)
        if tag_match:
            category_tag = tag_match.group(1).strip().lower()
            labels.append(category_tag)

        if not args.force and title in existing_titles:
            print(f"[-] Skipping duplicate: {title}")
            skipped_count += 1
            continue

        if args.dry_run:
            print(f"[DRY-RUN] Create issue: {title} | Labels: {','.join(labels)}")
            created_count += 1
            continue

        cmd = [
            "gh",
            "issue",
            "create",
            "--repo",
            args.repo,
            "--title",
            title,
            "--body",
            body,
        ]
        for label in labels:
            cmd.extend(["--label", label])

        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            url = res.stdout.strip()
            print(f"[+] Created: {title} -> {url}")
            created_count += 1
            existing_titles.add(title)
        else:
            if "label" in res.stderr.lower():
                fallback_cmd = ["gh", "issue", "create", "--repo", args.repo, "--title", title, "--body", body]
                fallback_res = subprocess.run(fallback_cmd, capture_output=True, text=True)
                if fallback_res.returncode == 0:
                    url = fallback_res.stdout.strip()
                    print(f"[+] Created (unlabeled): {title} -> {url}")
                    created_count += 1
                    existing_titles.add(title)
                else:
                    print(f"[!] Failed to create: {title}\n{fallback_res.stderr.strip()}")
            else:
                print(f"[!] Failed to create: {title}\n{res.stderr.strip()}")

        time.sleep(args.delay)

    print(f"\nSummary: {created_count} processed, {skipped_count} skipped.")


if __name__ == "__main__":
    main()
