# Recipe Format

Recipes are stored in a plain JSON file (default: `data/recipes.json`). You can edit it by hand or use `ffxiv-tracker add-recipe`.

## Structure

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
    }
  ]
}
```

## Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | yes | Human-readable recipe name shown in output |
| `result_item_id` | integer | yes | FFXIV item ID of the crafted result (used for sale price lookup) |
| `materials` | array | yes | List of material objects, each with `item_id`, `name`, `quantity` |

### Material fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `item_id` | integer | yes | FFXIV item ID of the material |
| `name` | string | yes | Human-readable material name |
| `quantity` | integer | yes | How many of this material are consumed per craft |

## Example file with multiple recipes

See [`data/recipes.json`](../data/recipes.json) for a working example with five recipes.

## Validation rules

Run `ffxiv-tracker validate --data data/recipes.json` to check:

- Recipe names must be non-empty and unique
- `result_item_id` must be a positive integer
- At least one material is required per recipe
- Each material needs a positive `item_id` and positive `quantity`

## Where to find item IDs

- [FFXIV Teamcraft](https://ffxivteamcraft.com/) — search for items and see their IDs in the URL
- [Garland Tools database](https://garlandtools.org/) — searchable item database
- In-game: some addons and plugins display item IDs

## Keeping recipes current

FFXIV patches can change recipes and item IDs. Review your `data/recipes.json` after major patches to make sure IDs still match.