#!/usr/bin/env python3
"""Write the one-line entry to the output directory."""

import os
import sys

LINE = "New recurring calendar event, 2:14 AM: 'Eating shredded cheese by the handful. No plate. Door open.' Attendance so far: perfect."


def pick_output_dir():
    # Prefer the directory the runner hands us, then the usual mounts.
    # A path can look writable and still refuse the write, so probe it
    # with a throwaway file before trusting it.
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output"])

    seen = set()
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.add(candidate)
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    output_dir = pick_output_dir()
    if output_dir is None:
        print("No writable output directory found.", file=sys.stderr)
        return 0
    path = os.path.join(output_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError as exc:
        print(f"Could not write {path}: {exc}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
