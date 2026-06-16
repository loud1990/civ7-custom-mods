# Religion template

**Verification: PATTERN / UNCERTAIN** — Civ VII religion (Exploration-age faith system) defines a
`Religions` row plus `Beliefs` bound to GameEffects modifiers. Belief class ids and exact columns are
**not confirmed** in this project's research — mirror a shipped religion/belief from the
Exploration-age data before shipping.

## Files

| File | Purpose |
|---|---|
| `lou-religion-template.modinfo` | Manifest, gated to `AGE_EXPLORATION`. |
| `data/religion.xml` | `Religions` + `Beliefs` + `BeliefModifiers`. |
| `data/religion-gameeffects.xml` | The belief's effect. |
| `text/en_us/en_US_Text.xml` | English strings. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-religion-template`, and the `LOC_*` text.
2. Set `BeliefClassType` (founder / follower / enhancer / pantheon) and edit the belief effect.
3. Add more beliefs by repeating the `Beliefs` + `BeliefModifiers` rows with new ids.

## Notes — confirm against shipped data

- **UNCERTAIN:** belief class id strings, whether religions need a custom symbol/icon registered, and
  how custom religions enter the foundable pool. Diff a shipped religion + belief.
- A religion symbol needs the icon pipeline (`RELIGION_LOU_TEMPLATE`).
