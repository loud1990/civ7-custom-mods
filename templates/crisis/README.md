# Crisis template

**Verification: UNCERTAIN — do not ship as-is.**

Civ VII's Modern-age crisis system was **not** covered by this project's verified research. The
table/column names in `data/crisis.xml` (`Crises`, `CrisisModifiers`, `KIND_CRISIS`) are a
**structural guess** based on community discussion. Only the GameEffects modifier wrapper is verified.

This template exists to give you the right *shape* (age-gated Modern mod, a crisis definition bound
to a GameEffects penalty + narrative text). You must replace the schema with the real one.

## Before using

1. Open the shipped Modern-age data files and search for the real crisis tables:
   ```
   Base/modules/age-modern/data/   (look for files mentioning "crisis")
   ```
   (or the official mirror `mateicanavra/civ7-official-resources`).
2. Replace `Crises` / `CrisisModifiers` / `KIND_CRISIS` with the actual table and kind names and
   their real columns (trigger conditions, severity stages, etc.).
3. Keep the effect in `data/crisis-gameeffects.xml` (the GameEffects wrapper is verified) and adjust
   what the crisis does.

## Files

| File | Purpose |
|---|---|
| `lou-crisis-template.modinfo` | Manifest, gated to `AGE_MODERN`. |
| `data/crisis.xml` | **GUESS** crisis definition — replace with real schema. |
| `data/crisis-gameeffects.xml` | The crisis penalty modifier (wrapper verified). |
| `text/en_us/en_US_Text.xml` | Narrative strings. |

## Customize

After confirming the schema, replace `LOU_TEMPLATE`, `lou-crisis-template`, and the `LOC_*` text as
with the other templates.
