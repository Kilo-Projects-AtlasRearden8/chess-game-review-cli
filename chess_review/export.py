"""CSV export for chess game reviews."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from .models import GameReview

FIELDNAMES = [
    "id",
    "date",
    "white",
    "black",
    "opening",
    "result",
    "mistakes",
    "key_moves",
    "lessons",
    "notes",
]


def _join(values: Iterable[str]) -> str:
    return " | ".join(str(value) for value in values if value)


def export(reviews: Iterable[GameReview], output: Path) -> int:
    """Write reviews to a CSV file and return the number of rows written."""
    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for review in reviews:
            writer.writerow(
                {
                    "id": review.id,
                    "date": review.date,
                    "white": review.white,
                    "black": review.black,
                    "opening": review.opening,
                    "result": review.result,
                    "mistakes": _join(review.mistakes),
                    "key_moves": _join(review.key_moves),
                    "lessons": _join(review.lessons),
                    "notes": review.notes,
                }
            )
            count += 1
    return count
