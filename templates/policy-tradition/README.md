# Policy / Tradition template

**Verification: PATTERN** — Civ VII "policies" are **Traditions** slotted into your government.
Confirm the `Traditions` / `TraditionModifiers` columns against a shipped tradition before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-policy-tradition-template.modinfo` | Manifest, age-gated. |
| `data/tradition.xml` | `Traditions` row + `TraditionModifiers` link. |
| `data/tradition-gameeffects.xml` | The effect granted while slotted. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-policy-tradition-template`, and the `LOC_*` text.
2. Edit the effect in `data/tradition-gameeffects.xml` (any verified effect from schema ref §3).
3. **Unlock it:** by default a tradition needs a source. Use the `civic` template — its civic node
   unlocks `TRADITION_LOU_TEMPLATE` via `ProgressionTreeNodeUnlocks` (`TargetKind="KIND_TRADITION"`).
   You can ship both in one mod.

## Notes

- **UNCERTAIN:** whether a tradition needs an explicit slot/category column, and the exact unlock
  table. Mirror a shipped tradition + its civic node.
