"""Fail the workflow if a tracked file contains a blocked term.

The terms come from the PERSONAL_PATTERNS secret, never from this repository.
Format: one per line, "i:<regex>" (ignore case) or "c:<regex>" (case sensitive).
"""
import logging
import os
import re
import subprocess
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger("privacy-check")


def load_patterns(raw_text):
    """Turn the secret's text into compiled regular expressions."""
    patterns = []
    for line in raw_text.splitlines():
        if line.strip():
            flag, _, expression = line.partition(":")
            patterns.append(re.compile(expression, re.IGNORECASE if flag == "i" else 0))
    return patterns


def list_public_files():
    """Every tracked file, except this check itself."""
    output = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout
    return [path for path in output.splitlines() if not path.startswith(".github/")]


def find_blocked_lines(path, patterns):
    """Line numbers that match. The matched text is never returned, so it cannot reach the public log."""
    with open(path, encoding="utf-8", errors="ignore") as handle:
        return [number for number, line in enumerate(handle, 1) if any(p.search(line) for p in patterns)]


def main():
    patterns = load_patterns(os.environ.get("PERSONAL_PATTERNS", ""))
    # A missing secret must fail loudly, otherwise the check would pass while checking nothing.
    if not patterns:
        log.error("PERSONAL_PATTERNS secret is not set, so nothing was checked.")
        return 1

    files = list_public_files()
    failed = False
    for path in files:
        line_numbers = find_blocked_lines(path, patterns)
        if line_numbers:
            failed = True
            log.error("%s: blocked term on line(s) %s", path, line_numbers[:20])

    log.info("Checked %d files against %d patterns: %s", len(files), len(patterns), "FAILED" if failed else "clean")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
