# chess-review-cli

A tiny, local-first CLI for chess players who want to remember what they learned
from reviewing their games. Log the opening, mistakes, key moves, and lessons for
each game in local JSON, then export to CSV. No engine, no game assets, no
network, no accounts.

Built and maintained by Asdale Dynamics, LLC — beginner-friendly AI education,
books, and practical tools (dylanasdale.github.io).

## Usage

Install in editable mode:

```bash
pip install -e .
```

Add a review interactively:

```bash
chess-review add --interactive
```

Add a review non-interactively (good for scripts):

```bash
chess-review add --white "Dylan" --black "Opponent" --opening "Italian Game" --result "1-0" --interactive
```

List all saved reviews:

```bash
chess-review list
```

Show one review by id:

```bash
chess-review show <ID>
```

Export all reviews to CSV:

```bash
chess-review export reviews.csv
```

Delete a review:

```bash
chess-review delete <ID>
```

Use a custom storage file instead of the default `data/reviews.json`:

```bash
CHESS_REVIEW_DATA=/path/to/reviews.json chess-review add --interactive
```

Or run without installing:

```bash
python -m chess_review add --interactive
```

## What it stores

Each review is a JSON object with: id, date, white, black, opening, result,
mistakes, key_moves, lessons, and notes. Data lives in `data/reviews.json` next
to the project folder (or wherever `CHESS_REVIEW_DATA` points). Everything is
local-first: no server, no cloud, no telemetry.

## Tests

```bash
python -m pytest
```

or

```bash
python -m unittest discover -s tests
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: Asdale Dynamics, LLC.
