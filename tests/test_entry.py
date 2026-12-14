"""Tests for chess game review entry logic."""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

from chess_review.export import export as export_reviews
from chess_review.models import GameReview
from chess_review.storage import DEFAULT_DATA_FILE, add, find, load, remove


class TempStore:
    """Context helper that points CHESS_REVIEW_DATA at a temp JSON file."""

    def __init__(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.path = Path(self._tmpdir.name) / "reviews.json"

    def __enter__(self) -> Path:
        self._old = os.environ.get("CHESS_REVIEW_DATA")
        os.environ["CHESS_REVIEW_DATA"] = str(self.path)
        return self.path

    def __exit__(self, *exc_info: object) -> None:
        if self._old is None:
            os.environ.pop("CHESS_REVIEW_DATA", None)
        else:
            os.environ["CHESS_REVIEW_DATA"] = self._old
        self._tmpdir.cleanup()


class GameReviewTests(unittest.TestCase):
    def test_now_creates_entry_with_id_and_date(self):
        review = GameReview.now(
            white="Dylan", black="Opponent", opening="Italian Game", result="1-0"
        )
        self.assertTrue(review.id)
        self.assertRegex(review.date, r"\d{4}-\d{2}-\d{2}")
        self.assertEqual(review.white, "Dylan")
        self.assertEqual(review.black, "Opponent")
        self.assertEqual(review.opening, "Italian Game")
        self.assertEqual(review.result, "1-0")
        self.assertEqual(review.mistakes, [])
        self.assertEqual(review.lessons, [])

    def test_validation_rejects_missing_required_fields(self):
        review = GameReview(id="", date="", white="", black="", opening="", result="")
        problems = review.validate()
        self.assertEqual(
            problems,
            [
                "id is required",
                "date is required",
                "white player is required",
                "black player is required",
                "opening is required",
                "result is required",
            ],
        )

    def test_add_mistake_deduplicates_and_ignores_blank(self):
        review = GameReview.now("A", "B", "Sicilian", "1/2-1/2")
        review.add_mistake("hung a pawn")
        review.add_mistake("hung a pawn")
        review.add_mistake("")
        review.add_mistake("   ")
        self.assertEqual(review.mistakes, ["hung a pawn"])

    def test_add_key_move_and_lesson(self):
        review = GameReview.now("A", "B", "Sicilian", "0-1")
        review.add_key_move("e5")
        review.add_key_move("Nf3")
        review.add_lesson("control the center")
        self.assertEqual(review.key_moves, ["e5", "Nf3"])
        self.assertEqual(review.lessons, ["control the center"])

    def test_to_dict_and_from_dict_round_trip(self):
        original = GameReview.now("A", "B", "French", "0-1")
        original.add_lesson("advance the c-pawn")
        restored = GameReview.from_dict(original.to_dict())
        self.assertEqual(restored.id, original.id)
        self.assertEqual(restored.lessons, ["advance the c-pawn"])


class StorageTests(unittest.TestCase):
    def test_add_find_remove_round_trip(self):
        with TempStore() as path:
            review = GameReview.now("A", "B", "Caro-Kann", "1-0")
            saved = add(review, path)
            self.assertEqual(saved.id, review.id)

            found = find(review.id, path)
            self.assertIsNotNone(found)
            self.assertEqual(found.opening, "Caro-Kann")

            all_reviews = load(path)
            self.assertEqual(len(all_reviews), 1)

            self.assertTrue(remove(review.id, path))
            self.assertIsNone(find(review.id, path))
            self.assertEqual(len(load(path)), 0)

    def test_remove_returns_false_for_unknown_id(self):
        with TempStore() as path:
            self.assertFalse(remove("nope", path))

    def test_save_creates_parent_directory(self):
        with TempStore() as path:
            # path's parent already exists via tempdir; test a nested missing dir
            nested = Path(tempfile.mkdtemp()) / "deep" / "nested" / "reviews.json"
            review = GameReview.now("A", "B", "London", "1/2-1/2")
            add(review, nested)
            self.assertTrue(nested.exists())
            self.assertEqual(len(load(nested)), 1)

    def test_default_path_constant(self):
        self.assertEqual(str(DEFAULT_DATA_FILE), "data/reviews.json")


class ExportTests(unittest.TestCase):
    def test_csv_export_writes_header_and_rows(self):
        with TempStore() as path:
            review = GameReview.now("A", "B", "Queen's Gambit", "1-0")
            review.add_mistake("blundered a piece")
            review.add_lesson("double check before moving")
            add(review, path)

            out = Path(tempfile.mkdtemp()) / "out.csv"
            count = export_reviews(load(path), out)
            self.assertEqual(count, 1)

            text = out.read_text(encoding="utf-8")
            self.assertIn("id,date,white,black,opening,result", text)
            self.assertIn("Queen's Gambit", text)
            self.assertIn("blundered a piece", text)
            self.assertIn("double check before moving", text)

    def test_empty_export_writes_header_only(self):
        out = Path(tempfile.mkdtemp()) / "empty.csv"
        count = export_reviews([], out)
        self.assertEqual(count, 0)
        text = out.read_text(encoding="utf-8")
        self.assertEqual(text.strip(), "id,date,white,black,opening,result,mistakes,key_moves,lessons,notes")


if __name__ == "__main__":
    unittest.main()
