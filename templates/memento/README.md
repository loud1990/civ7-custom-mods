# Memento template

**Verification: VERIFIED** — mirrors the memento pattern from the working Cromwell/Gilgamesh
community leader mod.

A standalone memento (the small relics you equip a leader with at game setup) granting a flat yield.

## Files

| File | Purpose |
|---|---|
| `lou-memento-template.modinfo` | Manifest. Loads game + shell scopes. |
| `data/mementos.xml` | Game-scope `Mementos` row + `MementoModifiers` link. |
| `data/mementos-gameeffects.xml` | The modifier the memento applies. |
| `config/config.xml` | Shell-scope `Mementos` row (so it shows in setup; different columns). |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE` → your suffix (e.g. `MEMENTO_GOLDEN_MASK` → suffix `GOLDEN_MASK`),
   `lou-memento-template` → your mod id, and the `LOC_*` English text.
2. Change the effect in `data/mementos-gameeffects.xml` — swap the `effect`, `collection`, and
   `Argument`s for any verified pattern in `docs/civ7-schema-reference.md` §3.
3. Set the display `Tag` (Cultural/Military/Economic/…) and `Tier` in `data/mementos.xml`.

## Notes

- `<String context="Preview">` must point at the functional-description LOC tag — that text is what
  the memento card shows.
- **UNCERTAIN:** mementos not tied to a leader legend path may need a `LegendPathsRewards` unlock
  entry to appear; verify in-game and check `Logs/Database.log`.
- Memento icons (`mem_min_*` PNG + IconDefinitions) are omitted here for simplicity; add them the
  same way as the leader-icons pipeline if you want custom art.
