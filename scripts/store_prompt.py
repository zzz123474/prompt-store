#!/usr/bin/env python3
"""
Prompt Store - Appends a new prompt entry to prompt-log.md

Usage:
    store_prompt.py --content "prompt text" [--category "tag"]
    store_prompt.py --file /path/to/content.txt [--category "tag"]

Options:
    --content   The prompt text to store (use --file for long content)
    --file      Path to a file containing the prompt text
    --category  Category tag (default: general)
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

if sys.platform == "win32":
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SKILL_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = SKILL_DIR / "prompt-log.md"


def store_prompt(content: str, category: str) -> None:
    """Prepend a new prompt entry to prompt-log.md."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"\n## [{timestamp}] {category}\n\n{content.strip()}\n\n---\n"

    # Read existing content (if any)
    existing = ""
    header = "# Prompt Log\n\nA chronological log of stored prompts.\n\n---\n"
    BOM = "\ufeff"
    if LOG_FILE.exists():
        raw = LOG_FILE.read_text(encoding="utf-8-sig")
        existing = raw.lstrip(BOM)
    else:
        existing = header

    # Prepend the new entry after the header
    if existing.startswith(header):
        new_content = existing.replace(header, header + entry)
    else:
        new_content = header + entry + existing

    LOG_FILE.write_text(new_content, encoding="utf-8-sig")
    print(f"Prompt saved to {LOG_FILE}")
    print(f"  Timestamp : {timestamp}")
    print(f"  Category  : {category}")
    print(f"  Length    : {len(content.strip())} chars")


def main():
    parser = argparse.ArgumentParser(description="Store a prompt to prompt-log.md")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--content", type=str, help="Prompt text to store")
    group.add_argument("--file", type=str, help="Path to file containing prompt text")
    parser.add_argument("--category", type=str, default="general",
                        help="Category tag (default: general)")
    args = parser.parse_args()

    if args.file:
        file_path = Path(args.file)
        if not file_path.exists():
            print(f"Error: File not found: {file_path}", file=sys.stderr)
            sys.exit(1)
        content = file_path.read_text(encoding="utf-8")
    else:
        content = args.content

    if not content.strip():
        print("Error: Prompt content is empty", file=sys.stderr)
        sys.exit(1)

    store_prompt(content, args.category)


if __name__ == "__main__":
    main()
