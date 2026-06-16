# Wonder template

**Verification: PATTERN** — a World Wonder is a constructible with `ConstructibleClass="WONDER"`.
Confirm wonder-specific columns (global uniqueness, build restrictions) against a shipped wonder
like `BUILDING_PYRAMIDS` before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-wonder-template.modinfo` | Manifest, age-gated (Antiquity). |
| `data/wonder.xml` | `Constructibles` (class WONDER) + flat yields + valid districts + modifier link. |
| `data/wonder-gameeffects.xml` | The wonder's empire-wide signature bonus. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_WONDER`, `lou-wonder-template`, and the `LOC_*` text.
2. Wonders should feel impactful: keep `Cost` high (~400+ in Antiquity, scale up by age) and put the
   memorable effect in the GameEffects modifier.
3. Keep `Criteria` `AgeInUse` and `Constructibles.Age` in sync.

## Notes

- **UNCERTAIN:** the exact column/flag that enforces "only one in the world." If duplicates can be
  built, copy the global-uniqueness setup from a shipped wonder's `Buildings` row.
- Add a custom icon the same way as other constructibles (ImportFiles + IconDefinitions).
