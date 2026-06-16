# Promotion template

**Verification: PATTERN / UNCERTAIN** — a unit promotion (the same machinery builds Army Commander
ability trees). `UnitPromotions` / `UnitPromotionModifiers` shapes follow the community modding-tools
schema; confirm columns, the promotion class, and the per-unit modifier collection against a shipped
promotion before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-promotion-template.modinfo` | Manifest (always). |
| `data/promotion.xml` | `UnitPromotions` row + `UnitPromotionModifiers` link. |
| `data/promotion-gameeffects.xml` | The effect applied to the promoted unit. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-promotion-template`, and the `LOC_*` text.
2. Set `PromotionClass` to the unit family that can take it (infantry, cavalry, naval, commander…)
   and `Tier`/`Level` for tree placement.
3. Edit the effect in `data/promotion-gameeffects.xml`.
4. Chain promotions with a prereq row (see the commented example).

## Notes — confirm against shipped data

- **UNCERTAIN:** `KIND_UNIT_PROMOTION` name; `UnitPromotions` columns; the prereq table name; and the
  correct `collection`/`effect` for a per-unit modifier (`COLLECTION_UNIT` is the assumed scope).
  Diff a shipped promotion.
- Commander ability trees use this same system — set the commander promotion class.
