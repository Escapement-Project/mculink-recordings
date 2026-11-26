"""Check every recording here against the sidecar beside it.

    uv run python -I check.py [--tickwave BIN] [--full] [ROOT]

For each `NAME.annotations.toml` under ROOT (this folder by default), with tickwave:
`bundle --check` holds the recording to carry that same sidecar, and `annotations check --decode`
checks the sidecar, binds its [[decode]] tables and resolves each alias from the recording's decode
record, which must be current. A page shows what a recording carries, so a sidecar changed beside it
without bundling again would pass the second check and still differ on the page.

--full also decodes each recording whole, twice: `decode --check --full` compares the result with
the record, and `annotations check --full` each alias's item with the record's."""
import argparse
import subprocess
import sys
import tomllib
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument("--tickwave", default="tickwave")
    ap.add_argument("--full", action="store_true", help="decode each recording whole and compare")
    args = ap.parse_args()
    problems, checked = [], 0
    for toml in sorted(args.root.rglob("*.annotations.toml")):
        rec = toml.parent / tomllib.loads(toml.read_text())["recording"]
        checked += 1
        runs = [["bundle", str(rec), str(toml), "--check"],
                ["annotations", "check", str(rec), str(toml), "--decode", *(["--full"] if args.full else [])]]
        if args.full:
            runs.append(["decode", str(rec), "--check", "--full"])
        for cmd in runs:
            run = subprocess.run([args.tickwave, *cmd], capture_output=True, text=True)
            if run.returncode:
                problems.append(f"{rec.relative_to(args.root)}: tickwave {' '.join(cmd[:2])}: "
                                f"{(run.stdout + run.stderr).strip()}")
    for p in problems:
        print(p)
    print(f"{checked} recordings, {len(problems)} problems")
    return 1 if problems or not checked else 0


if __name__ == "__main__":
    sys.exit(main())
