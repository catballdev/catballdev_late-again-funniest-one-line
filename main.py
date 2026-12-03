"""Entry runner for the make.fun 'Late Again: Funniest One-Line Excuse' competition.

Reads the entry line from ``line.txt`` next to this script (regardless of the
current working directory) and deterministically writes its exact bytes to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``) with
world-readable ``0644`` permissions.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    # Fall back to /output whenever MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt to entry.txt inside the configured output directory."""
    # Anchor to this script's directory so running from any cwd finds line.txt.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_dest = output_dir / "entry.txt"
    # Copy raw bytes to keep output deterministic and preserve exact UTF-8/LF.
    entry_dest.write_bytes(entry_source.read_bytes())
    os.chmod(entry_dest, 0o644)


if __name__ == "__main__":
    main()
