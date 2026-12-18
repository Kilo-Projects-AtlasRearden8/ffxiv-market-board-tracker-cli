# FFXIV Market Board Tracker CLI

A local-first command-line tool for FFXIV crafters who want to find profitable crafts. It tracks gil spent on materials, current market board sale prices, and calculates profit per craft so you can see which items are worth making — without leaving your terminal.

Built by **Asdale Dynamics, LLC** (Indiana, formed October 2026) — beginner-friendly tools for crafters, authors, and small business owners.

## What it does

FFXIV crafters currently check market board prices by hand: tabbing out to Universalis, writing down material costs, computing totals, and repeating for every candidate craft. This CLI automates that:

1. Reads a simple recipe file (item name, materials, quantities).
2. Fetches live market board prices from the Universalis API (no API key, no account).
3. Computes total material cost, sale price, profit, and profit-per-gil-spent.
4. Prints a ranked table so you can see the most profitable crafts at a glance.

Everything stays local. No keys, no tracking, no personal data.

## Installation

### Requirements

- Python 3.9 or later
- `pip` (comes with Python)

### Install from source

```bash
# Clone or download this project, then:
cd ffxiv-market-board-tracker-cli
pip install -e .
```

### Or run directly without installing

```bash
cd ffxiv-market-board-tracker-cli
python -m ffxiv_tracker --help
```

## Usage

### View all available commands

```bash
ffxiv-tracker --help
```

### List recipes in your data file

```bash
ffxiv-tracker list-recipes
```

### Fetch live prices and calculate profits for all recipes

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise"
```

Replace `Aether` with your data center and `Adamantoise` with your world/server name.

### Calculate profit for a single recipe by name

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise" --recipe "Grade 1 Strength Materia"
```

### Export results to CSV

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise" --csv profits.csv
```

### Show a recipe's details

```bash
ffxiv-tracker show --data data/recipes.json --recipe "Grade 1 Strength Materia"
```

### Add a new recipe interactively

```bash
ffxiv-tracker add-recipe --data data/recipes.json
```

### Validate your recipe file without fetching prices

```bash
ffxiv-tracker validate --data data/recipes.json
```

## Example output

```
$ ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise"

Fetching prices from Universalis (Aether / Adamantoise)...

Recipe                              Cost(gil)   Sale(gil)   Profit(gil)   ROI(%)
----------------------------------  ----------  ----------  ------------  -------
Grade 1 Strength Materia            850         1200        350             41.18
Grade 1 Dexterity Materia           920         1300        380             41.30
Grade 1 Vitality Materia            880         1150        270             30.68
Iron Ingot                          4200        5100        900             21.43
Mythril Ingot                       12500       14000       1500            12.00

Top profit: Grade 1 Dexterity Materia (380 gil)
```

## Recipe file format

Recipes live in a JSON file. Here is an example (`data/recipes.json`):

```json
{
  "recipes": [
    {
      "name": "Grade 1 Strength Materia",
      "result_item_id": 12345,
      "materials": [
        {"item_id": 1001, "name": "Wind Shard", "quantity": 4},
        {"item_id": 1002, "name": "Fire Shard", "quantity": 4},
        {"item_id": 2001, "name": "Notorious Component", "quantity": 1}
      ]
    },
    {
      "name": "Iron Ingot",
      "result_item_id": 12346,
      "materials": [
        {"item_id": 3001, "name": "Iron Ore", "quantity": 4},
        {"item_id": 1003, "name": "Fire Crystal", "quantity": 2}
      ]
    }
  ]
}
```

Fields:
- `name` — human-readable recipe name (used in output).
- `result_item_id` — FFXIV item ID for the crafted item (used to look up sale price).
- `materials` — list of materials, each with `item_id`, `name`, and `quantity`.

You can find item IDs on sites like [FFXIV Teamcraft](https://ffxivteamcraft.com/) or [Garland Tools](https://garlandtools.org/).

## Local-first by design

- No API keys required — Universalis public endpoints are used.
- No user accounts or tracking.
- All data stays on your machine. Recipe files are plain JSON you control.
- Works offline once prices have been fetched (cached in memory for the session).

## Testing

```bash
pip install pytest
pytest
```

All tests run offline with mocked data — no network required.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is a beginner-friendly AI education and practical tools company founded by Dylan Asdale, a registered nurse turned AI author in Indiana. The LLC publishes books, guides, and open-source software that explains technology plainly and helps people get things done. This FFXIV Market Board Tracker CLI is one of those practical tools — built to be clear, warm, tested, and local-first.

Learn more at [dylanasdale.github.io](https://dylanasdale.github.io).