# Civilization template

**Verification: PATTERN** — a full civilization touches many tables and is the most involved content
type. This scaffold is structurally complete but several columns/tables are **UNCERTAIN**. Copy a
shipped Antiquity civ from `Base/modules/age-antiquity/data/` and diff before shipping.

## Files

| File | Scope | Purpose |
|---|---|---|
| `lou-civilization-template.modinfo` | both | Manifest (game age-gated, shell always). |
| `data/civilization.xml` | game | `Civilizations` + trait + tags + items + start bias. |
| `data/civilization-gameeffects.xml` | game | The civ's unique-ability modifier. |
| `config/config.xml` | shell | Civ select-screen rows. |
| `text/en_us/en_US_Text.xml` | both | Name, description, adjective, ability text. |

## Customize

1. Replace `LOU_TEMPLATE`, `lou-civilization-template`, and the `LOC_*` text (don't forget the
   `Adjective`, used for city/unit naming).
2. Pick the age (set both the `Criteria`/`AgeInUse`/`Domain` and the `TAG_CIV_*` age tag consistently).
3. Edit the unique ability in `data/civilization-gameeffects.xml`.
4. Add the civ's unique unit and unique building (use the `unique-unit` / `unique-building`
   templates), then list them in `CivilizationItems`.
5. Pair with leaders: a leader's `config.xml` `LeaderUnlocks`/`LeaderCivilizationBias` can reference
   `CIVILIZATION_LOU_TEMPLATE` so leaders can transition into it.

## Notes — confirm against shipped data

- **UNCERTAIN:** `Civilization_Tags`/`CivilizationTags` exact tag ids; `CivilizationItems` vs
  `CivilizationItemSets`; the shell `Civilizations` column names; and **age-unlock chaining**
  (how a civ becomes available only in its age and via which earlier civ — likely a
  `LegacyCivilizations`-style table). These are the parts most likely to need fixes.
- A custom civ icon/symbol needs the icon pipeline (ImportFiles + IconDefinitions, id
  `CIVILIZATION_LOU_TEMPLATE`).
