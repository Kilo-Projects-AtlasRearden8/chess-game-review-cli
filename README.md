# chess-review-cli

A tiny, local-first command-line tool for chess players who want to remember what
they learned from reviewing their games. Log the opening, mistakes, key moves,
and lessons for each game in a local JSON file, then export everything to CSV.
No engine, no game assets, no network, no accounts — just your notes, stored on
your computer.

Built and maintained by Asdale Dynamics, LLC — beginner-friendly AI education,
books, and practical tools (dylanasdale.github.io).

## Who this is for

You play chess online (Lichess, Chess.com, or over the board) and review your
games afterward. Today you might scribble notes on paper, type them into your
phone, or just try to remember. Paper gets lost. Phone notes have no structure.
Nothing lets you spot patterns across games.

This tool is for players who want a simple, searchable place to record:

* the opening you played
* the mistakes you made
* the key moves that decided the game
* the lessons you want to remember next time

It's beginner-friendly: plain commands, plain English, no jargon required.

## Usage

Install once:

```bash
pip install -e .
```

Add a review (you'll be prompted for each field):

```bash
chess-review add --interactive
```

Add a review without prompts (handy for scripts):

```bash
chess-review add --white "Dylan" --black "Opponent" --opening "Italian Game" --result "1-0"
```

List all your saved reviews:

```bash
chess-review list
```

See the full details of one review:

```bash
chess-review show <ID>
```

Export every review to a CSV file you can open in a spreadsheet:

```bash
chess-review export reviews.csv
```

Remove a review:

```bash
chess-review delete <ID>
```

Prefer not to install? Run it straight from the source:

```bash
python -m chess_review add --interactive
```

Store your reviews somewhere other than the default `data/reviews.json`:

```bash
CHESS_REVIEW_DATA=/path/to/reviews.json chess-review add --interactive
```

## What it stores

Each review is a JSON object with these fields: `id`, `date`, `white`, `black`,
`opening`, `result`, `mistakes`, `key_moves`, `lessons`, and `notes`.

Data lives in `data/reviews.json` next to the project folder (or wherever
`CHESS_REVIEW_DATA` points). Everything is local-first: no server, no cloud, no
telemetry, nothing leaves your machine.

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
