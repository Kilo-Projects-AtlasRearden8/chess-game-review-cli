"""Data models for chess game reviews."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Iterable


@dataclass
class GameReview:
    """A single reviewed chess game.

    All fields are plain Python types so entries serialize to JSON cleanly
    and can be edited by hand if needed.
    """

    id: str
    date: str
    white: str
    black: str
    opening: str
    result: str
    mistakes: list[str] = field(default_factory=list)
    key_moves: list[str] = field(default_factory=list)
    lessons: list[str] = field(default_factory=list)
    notes: str = ""

    @classmethod
    def now(cls, white: str, black: str, opening: str, result: str) -> GameReview:
        """Create a review stamped with the current UTC date."""
        review_id = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
        return cls(
            id=review_id,
            date=datetime.now(timezone.utc).strftime("%Y-%m-%d"),
            white=white.strip(),
            black=black.strip(),
            opening=opening.strip(),
            result=result.strip(),
        )

    def add_mistake(self, mistake: str) -> None:
        mistake = mistake.strip()
        if mistake and mistake not in self.mistakes:
            self.mistakes.append(mistake)

    def add_key_move(self, move: str) -> None:
        move = move.strip()
        if move and move not in self.key_moves:
            self.key_moves.append(move)

    def add_lesson(self, lesson: str) -> None:
        lesson = lesson.strip()
        if lesson and lesson not in self.lessons:
            self.lessons.append(lesson)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "date": self.date,
            "white": self.white,
            "black": self.black,
            "opening": self.opening,
            "result": self.result,
            "mistakes": self.mistakes,
            "key_moves": self.key_moves,
            "lessons": self.lessons,
            "notes": self.notes,
        }

    @classmethod
    def from_dict(cls, data: dict) -> GameReview:
        return cls(
            id=str(data.get("id", "")),
            date=str(data.get("date", "")),
            white=str(data.get("white", "")),
            black=str(data.get("black", "")),
            opening=str(data.get("opening", "")),
            result=str(data.get("result", "")),
            mistakes=list(data.get("mistakes", [])),
            key_moves=list(data.get("key_moves", [])),
            lessons=list(data.get("lessons", [])),
            notes=str(data.get("notes", "")),
        )

    def validate(self) -> list[str]:
        """Return a list of human-readable validation problems, if any."""
        problems: list[str] = []
        if not self.id:
            problems.append("id is required")
        if not self.date:
            problems.append("date is required")
        if not self.white:
            problems.append("white player is required")
        if not self.black:
            problems.append("black player is required")
        if not self.opening:
            problems.append("opening is required")
        if not self.result:
            problems.append("result is required")
        return problems
