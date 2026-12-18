Problem: FFXIV crafters manually check market board prices for materials and finished goods across multiple items to find profitable crafts, which is time-consuming and error-prone. Example: A crafter wants to know if crafting "Grade 1 Strength Materia" is profitable today — they must look up 5+ material prices and the sale price, calculate total cost vs revenue, and repeat for 20+ crafts.

Who: FFXIV players who craft for gil (gold-makers, crafters leveling via market board sales, FC crafters supplying raid consumables).

Today: They alt-tab to websites like Universalis or Garland Tools, manually note prices in spreadsheets or paper, recalculate when prices shift. It's slow, breaks flow, and misses opportunities when prices change mid-session.

Alternatives: 
1. Universalis app/website — shows prices but no built-in profit calculator per craft; requires manual recipe lookup and math.
2. Teamcraft (ffxivteamcraft.com) — has crafting simulator and profit tools but is web-only, heavy, requires account, and syncs to servers (not local-first).

Why this wins: Local-first CLI that reads a simple recipe file, fetches live prices from Universalis API (no key needed), computes profit/gil-per-hour per craft, and outputs a ranked table. Runs offline after one fetch, no account, no tracking, scriptable for automation.

VERDICT: BUILD