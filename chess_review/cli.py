"""Command-line interface for the chess game review logger."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Sequence

from .export import export as export_reviews
from .models import GameReview
from .storage import DEFAULT_DATA_FILE, add, find, load, remove


def _prompt(label: str, default: str = "") -> str:
    if default:
        prompt = f"{label} [{default}]: "
    else:
        prompt = f"{label}: "
    value = input(prompt).strip()
    if not value and default:
        return default
    return value


def _prompt_list(label: str) -> list[str]:
    print(f"{label} (blank line to finish):")
    items: list[str] = []
    while True:
        try:
            line = input("  > ").strip()
        except EOFError:
            break
        if not line:
            break
        items.append(line)
    return items


def cmd_add(args: argparse.Namespace) -> int:
    data_path = Path(args.data) if args.data else None
    white = args.white or _prompt("White player")
    black = args.black or _prompt("Black player")
    opening = args.opening or _prompt("Opening")
    result = args.result or _prompt("Result (1-0 / 0-1 / 1/2-1/2 *)")

    review = GameReview.now(white=white, black=black, opening=opening, result=result)

    if args.interactive or not any([args.white, args.black, args.opening, args.result]):
        review.notes = _prompt("Notes (optional)")
        review.mistakes = _prompt_list("Mistakes")
        review.key_moves = _prompt_list("Key moves")
        review.lessons = _prompt_list("Lessons learned")

    try:
        add(review, data_path)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"saved review {review.id} ({review.date})")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    data_path = Path(args.data) if args.data else None
    reviews = load(data_path)
    if not reviews:
        print("no reviews yet")
        return 0
    print(f"{'ID':<16} {'DATE':<12} {'WHITE':<14} {'BLACK':<14} {'OPENING':<20} RESULT")
    for review in reviews:
        print(
            f"{review.id:<16} {review.date:<12} {review.white:<14} "
            f"{review.black:<14} {review.opening:<20} {review.result}"
        )
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    data_path = Path(args.data) if args.data else None
    review = find(args.review_id, data_path)
    if review is None:
        print(f"review {args.review_id} not found", file=sys.stderr)
        return 1
    print(f"id:       {review.id}")
    print(f"date:     {review.date}")
    print(f"white:    {review.white}")
    print(f"black:    {review.black}")
    print(f"opening:  {review.opening}")
    print(f"result:   {review.result}")
    if review.mistakes:
        print("mistakes:")
        for mistake in review.mistakes:
            print(f"  - {mistake}")
    if review.key_moves:
        print("key moves:")
        for move in review.key_moves:
            print(f"  - {move}")
    if review.lessons:
        print("lessons:")
        for lesson in review.lessons:
            print(f"  - {lesson}")
    if review.notes:
        print(f"notes:    {review.notes}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    data_path = Path(args.data) if args.data else None
    output = Path(args.output)
    reviews = load(data_path)
    count = export_reviews(reviews, output)
    print(f"exported {count} review(s) to {output}")
    return 0


def cmd_delete(args: argparse.Namespace) -> int:
    data_path = Path(args.data) if args.data else None
    if remove(args.review_id, data_path):
        print(f"removed review {args.review_id}")
        return 0
    print(f"review {args.review_id} not found", file=sys.stderr)
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="chess-review",
        description="Log chess game reviews locally: opening, mistakes, key moves, lessons.",
    )
    parser.add_argument(
        "--data",
        metavar="PATH",
        help=f"path to the JSON reviews file (default: {DEFAULT_DATA_FILE})",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="add a new game review")
    add_parser.add_argument("--white", metavar="NAME", help="white player name")
    add_parser.add_argument("--black", metavar="NAME", help="black player name")
    add_parser.add_argument("--opening", metavar="NAME", help="opening played")
    add_parser.add_argument(
        "--result", metavar="RESULT", help="game result (1-0 / 0-1 / 1/2-1/2 *)"
    )
    add_parser.add_argument(
        "--interactive",
        action="store_true",
        help="prompt for mistakes, key moves, lessons, and notes",
    )
    add_parser.set_defaults(func=cmd_add)

    list_parser = subparsers.add_parser("list", help="list all saved reviews")
    list_parser.set_defaults(func=cmd_list)

    show_parser = subparsers.add_parser("show", help="show a single review")
    show_parser.add_argument("review_id", metavar="ID", help="review id")
    show_parser.set_defaults(func=cmd_show)

    export_parser = subparsers.add_parser("export", help="export reviews to CSV")
    export_parser.add_argument("output", metavar="CSV", help="output CSV path")
    export_parser.set_defaults(func=cmd_export)

    delete_parser = subparsers.add_parser("delete", help="delete a review by id")
    delete_parser.add_argument("review_id", metavar="ID", help="review id")
    delete_parser.set_defaults(func=cmd_delete)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
