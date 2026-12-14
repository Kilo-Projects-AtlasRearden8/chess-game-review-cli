"""Local JSON storage for chess game reviews."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Iterable

from .models import GameReview

DEFAULT_DATA_DIR = Path("data")
DEFAULT_DATA_FILE = DEFAULT_DATA_DIR / "reviews.json"


class StorageError(Exception):
    """Raised when the review store cannot be read or written."""


def default_path() -> Path:
    """Resolve the storage file path from env or the default location."""
    override = os.environ.get("CHESS_REVIEW_DATA")
    if override:
        return Path(override)
    return DEFAULT_DATA_FILE


def load(path: Path | None = None) -> list[GameReview]:
    """Load all reviews from the JSON store.

    Returns an empty list when the file does not exist yet.
    """
    file_path = path if path is not None else default_path()
    if not file_path.exists():
        return []
    try:
        with file_path.open("r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except json.JSONDecodeError as exc:
        raise StorageError(f"cannot parse {file_path}: {exc}") from exc
    except OSError as exc:
        raise StorageError(f"cannot read {file_path}: {exc}") from exc
    if not isinstance(raw, list):
        raise StorageError(f"unexpected store format in {file_path}: expected a list")
    return [GameReview.from_dict(item) for item in raw]


def save(reviews: Iterable[GameReview], path: Path | None = None) -> None:
    """Atomically write all reviews to the JSON store."""
    file_path = path if path is not None else default_path()
    file_path.parent.mkdir(parents=True, exist_ok=True)
    payload = [review.to_dict() for review in reviews]
    try:
        fd, tmp_name = tempfile.mkstemp(
            dir=str(file_path.parent), prefix=".reviews-", suffix=".tmp"
        )
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        os.replace(tmp_name, file_path)
    except OSError as exc:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise StorageError(f"cannot write {file_path}: {exc}") from exc


def add(review: GameReview, path: Path | None = None) -> GameReview:
    """Append a validated review to the store and persist it."""
    problems = review.validate()
    if problems:
        raise ValueError("invalid review: " + "; ".join(problems))
    reviews = load(path)
    reviews.append(review)
    save(reviews, path)
    return review


def find(review_id: str, path: Path | None = None) -> GameReview | None:
    """Return the review with the given id, or None when not found."""
    for review in load(path):
        if review.id == review_id:
            return review
    return None


def remove(review_id: str, path: Path | None = None) -> bool:
    """Remove the review with the given id. Returns True if something was removed."""
    reviews = load(path)
    remaining = [review for review in reviews if review.id != review_id]
    if len(remaining) == len(reviews):
        return False
    save(remaining, path)
    return True
