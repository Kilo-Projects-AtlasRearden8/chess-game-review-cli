Problem: Amateur chess players review their games but forget what they learned because their notes live on paper or in their head. Real example: after a 15-minute blitz game on Lichess, a 1200-rated player scribbles opening mistakes on a napkin, loses the napkin by next week, and falls into the same opening trap again a month later with no searchable record of the prior lesson.

Who: Club-level chess players (roughly 800-1600 on Lichess/Chess.com) who review their own games after playing and want to remember openings, mistakes, key moves, and lessons.

Today: They review games on paper notebooks, phone notes, or memory. Paper gets lost, handwriting is unsearchable, phone notes have no structure, and nothing exports to CSV so patterns across games stay invisible.

Alternatives: 1) Lichess analysis board - strong engine analysis, but no personal lesson journal, no structured fields for opening/mistakes/lessons, and no local export of the player's own takeaways. 2) Chess.com game review - similar deep analysis, but notes are siloed in the platform and not exportable as a personal CSV library.

Why this wins: A tiny local-first CLI that logs opening, mistakes, key moves, and lessons per game into local JSON and exports CSV - searchable, portable, works offline, no engine or game assets needed, built for beginners who want plain English step-by-step review logging.

VERDICT: BUILD
