from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import exercises
from .checker import check

TEMPLATE = '''"""Exercise: {title}

{prompt}

Implement solve(data), then run:
    python -m pandas_numpy_trainer check {id}
"""

from __future__ import annotations

from typing import Any


def solve(data: Any) -> Any:
    raise NotImplementedError("implement solve()")
'''


def _solutions_dir(raw: str) -> Path:
    return Path(raw).resolve()


def _cmd_list(args: argparse.Namespace) -> int:
    rows = [e for e in exercises.ALL if args.topic is None or e.topic == args.topic]
    if not rows:
        print("no exercises matched", file=sys.stderr)
        return 1
    width = max(len(e.id) for e in rows)
    for e in rows:
        print(f"{e.id:<{width}}  {e.topic:<6}  {e.title}")
    return 0


def _cmd_show(args: argparse.Namespace) -> int:
    exercise = exercises.get(args.exercise)
    print(f"{exercise.id}  [{exercise.topic}]  {exercise.title}\n")
    print(exercise.prompt)
    return 0


def _cmd_new(args: argparse.Namespace) -> int:
    exercise = exercises.get(args.exercise)
    target = _solutions_dir(args.solutions_dir) / f"{exercise.id}.py"
    if target.exists() and not args.force:
        print(f"{target} already exists (use --force to overwrite)", file=sys.stderr)
        return 1
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        TEMPLATE.format(title=exercise.title, prompt=exercise.prompt, id=exercise.id),
        encoding="utf-8",
    )
    print(f"created {target}")
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    targets = exercises.ALL if args.all else (exercises.get(args.exercise),)
    solutions_dir = _solutions_dir(args.solutions_dir)
    failed = 0
    for exercise in targets:
        ok, message = check(exercise, solutions_dir)
        status = "PASS" if ok else "FAIL"
        print(f"{status}  {exercise.id}")
        if not ok:
            failed += 1
            print(f"      {message}")
    return 0 if failed == 0 else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pnt", description=__doc__)
    parser.add_argument(
        "--solutions-dir",
        default="solutions",
        help="where solution files live (default: ./solutions)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list exercises")
    p_list.add_argument("--topic", choices=("numpy", "pandas"))
    p_list.set_defaults(func=_cmd_list)

    p_show = sub.add_parser("show", help="show an exercise prompt")
    p_show.add_argument("exercise")
    p_show.set_defaults(func=_cmd_show)

    p_new = sub.add_parser("new", help="create a solution stub")
    p_new.add_argument("exercise")
    p_new.add_argument("--force", action="store_true", help="overwrite an existing file")
    p_new.set_defaults(func=_cmd_new)

    p_check = sub.add_parser("check", help="check one or all solutions")
    p_check.add_argument("exercise", nargs="?")
    p_check.add_argument("--all", action="store_true", help="check every exercise")
    p_check.set_defaults(func=_cmd_check)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "check":
        if bool(args.exercise) == bool(args.all):
            parser.error("check needs either an exercise id or --all")
    return int(args.func(args))
