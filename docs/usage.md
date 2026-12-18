# Usage Guide

The FFXIV Market Board Tracker CLI helps crafters find profitable items by comparing material costs against market board sale prices. Every command works offline except `calculate`, which fetches live prices from Universalis (no API key needed).

## Available commands

| Command | Purpose |
|---------|---------|
| `ffxiv-tracker --help` | Show all commands and options |
| `ffxiv-tracker list-recipes --data FILE` | List every recipe in your JSON file |
| `ffxiv-tracker show --data FILE --recipe NAME` | Show details for one recipe |
| `ffxiv-tracker add-recipe --data FILE` | Add a recipe interactively |
| `ffxiv-tracker validate --data FILE` | Check your recipe file for errors |
| `ffxiv-tracker calculate --data FILE --dc DC --world WORLD` | Fetch prices and rank profits |
| `ffxiv-tracker calculate --csv out.csv ...` | Also export results to CSV |

## Example: calculate profits for all recipes

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise"
```

Sample output:

```
Fetching prices from Universalis (Aether / Adamantoise)...

Recipe                              Cost(gil)   Sale(gil)   Profit(gil)   ROI(%)
----------------------------------  ----------  ----------  ------------  -------
Grade 1 Dexterity Materia           920         1300        380             41.30
Grade 1 Strength Materia            850         1200        350             41.18
Grade 1 Vitality Materia            880         1150        270             30.68
Iron Ingot                          4200        5100        900             21.43
Mythril Ingot                       12500       14000       1500            12.00

Top profit: Grade 1 Dexterity Materia (380 gil)
```

A `*` after a row means one or more materials had no price data — treat that row cautiously.

## Example: calculate one recipe

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise" --recipe "Iron Ingot"
```

## Example: export to CSV

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise" --csv profits.csv
```

Open `profits.csv` in a spreadsheet or import it into another tool.

## Example: validate your recipe file

```bash
ffxiv-tracker validate --data data/recipes.json
```

## Finding item IDs

Item IDs come from FFXIV itself. Useful references:

- [FFXIV Teamcraft](https://ffxivteamcraft.com/) — search items and crafting recipes
- [Garland Tools](https://garlandtools.org/) — item database with IDs
- [Universalis](https://universalis.app/) — market board data source used by this tool

## Tips

- Run `calculate` before each crafting session; prices change throughout the day.
- Keep your `data/recipes.json` under version control if you want to track recipe changes over time.
- The tool stores nothing on remote servers — all recipe data stays in your JSON file.