# STATUS: FFXIV Market Board Tracker CLI

## What was built

A local-first Python CLI tool for FFXIV crafters that tracks gil spent on materials, current market board sale prices, and calculates profit per craft to find profitable items to craft.

### Components

| File | Purpose |
|------|---------|
| `ffxiv_tracker/__init__.py` | Package init with version |
| `ffxiv_tracker/__main__.py` | Module entry point (`python -m ffxiv_tracker`) |
| `ffxiv_tracker/cli.py` | CLI with 6 commands: list-recipes, show, add-recipe, validate, calculate, --help |
| `ffxiv_tracker/recipes.py` | Recipe data model (Recipe, Material, RecipeBook) with validation |
| `ffxiv_tracker/profit.py` | Profit calculation engine (calculate_profit, calculate_all, ProfitResult) |
| `ffxiv_tracker/api.py` | Universalis API client (no API key required) |
| `data/recipes.json` | Sample recipe data with 5 crafting recipes |
| `tests/test_profit.py` | Profit math tests (6 tests) |
| `tests/test_recipes.py` | Recipe model tests (5 tests) |
| `docs/installation.md` | Installation guide |
| `docs/usage.md` | Usage guide with examples |
| `docs/recipes.md` | Recipe format reference |
| `README.md` | Project overview with Usage section |
| `LICENSE` | MIT License |
| `idea.md` | Project idea evaluation |
| `pyproject.toml` | Package configuration |
| `STATUS.md` | This file |

## How to run it

```bash
# Install
pip install -e .

# View help
ffxiv-tracker --help

# List recipes
ffxiv-tracker list-recipes --data data/recipes.json

# Validate recipe file
ffxiv-tracker validate --data data/recipes.json

# Calculate profits (fetch live prices from Universalis)
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise"

# Export to CSV
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise" --csv profits.csv

# Run tests
pip install pytest
pytest
```

## Verification results

- **Tests**: 11 tests pass (6 profit math + 5 recipe model), all offline, no network required
- **CLI**: All 6 commands work correctly (`--help`, `list-recipes`, `show`, `add-recipe`, `validate`, `calculate`)
- **Recipe validation**: Correctly catches duplicate names, missing materials, invalid IDs/quantities
- **Profit math**: Handles profit, loss, breakeven, zero-cost, and sorting by profit descending
- **LICENSE**: MIT License with exact copyright line "Copyright (c) 2026 Asdale Dynamics, LLC"
- **README**: Contains Usage section with copy-paste commands and credits Asdale Dynamics, LLC
- **Local-first**: No API keys, no accounts, no tracking, no personal data

## Known gaps

- `calculate` command requires network access to Universalis API (offline mode not yet implemented for cached prices)
- `add-recipe` writes recipe data but re-serializes dataclasses via `__dict__` which may not preserve all nested types perfectly on round-trip
- No world/region autocomplete — user must know exact data center and world names
- No price history or trend tracking — only current snapshot prices
- No configuration file for default data center/world
- Tests do not include API client tests (network-dependent, intentionally excluded for offline test requirement)

## Credits

Built by Asdale Dynamics, LLC (Indiana, formed October 2026). MIT License.
Copyright (c) 2026 Asdale Dynamics, LLC.