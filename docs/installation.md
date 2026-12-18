# Installation

Install the FFXIV Market Board Tracker CLI in a few minutes. No API keys, no accounts, no personal data required.

## Prerequisites

- Python 3.9 or later
- `pip` (included with Python)

## Step 1: Get the code

```bash
# If you have the project folder already:
cd ffxiv-market-board-tracker-cli

# Or download it as a ZIP and extract, then open the folder
```

## Step 2: Install the package

```bash
pip install -e .
```

The `-e` flag installs in "editable" mode, so changes you make to the source code take effect immediately.

## Step 3: Verify the installation

```bash
ffxiv-tracker --help
```

You should see the list of available commands:

```
usage: ffxiv-tracker [-h] {list-recipes,show,add-recipe,validate,calculate} ...
```

## Step 4: Add your recipes

Edit `data/recipes.json` or use the interactive command:

```bash
ffxiv-tracker add-recipe --data data/recipes.json
```

## Step 5: Run a calculation

```bash
ffxiv-tracker calculate --data data/recipes.json --dc Aether --world "Adamantoise"
```

Replace `Aether` and `Adamantoise` with your data center and world.

## Running tests

```bash
pip install pytest
pytest
```

All tests run offline with mocked data — no network required.

## Uninstall

```bash
pip uninstall ffxiv-market-board-tracker
```