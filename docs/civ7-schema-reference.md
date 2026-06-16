# Civ VII Modding — Schema Reference

Condensed, working reference for the template library. Sourced from the leader-mods research
(verified against the official game-file mirror `mateicanavra/civ7-official-resources` and the
working community mod `Stealcannon977/CIV7leader-mod`), extended with documented community patterns
for non-leader content. See verification tiers in `CLAUDE.md`.

> When a tier is not marked inline, assume **PATTERN** for non-leader tables (units,
> constructibles, progression trees, traditions, civilizations, crises) and confirm against the
> shipped `Base/modules/*` data files before relying on exact column names.

---

## 1. Mod anatomy (VERIFIED)

A mod is a folder with one `.modinfo` XML manifest plus the data files it references.

```
my-mod/
├── my-mod.modinfo          # required; xmlns="ModInfo"
├── config/*.xml            # shell-scope DB (frontend / game-setup)
├── data/*.xml              # game-scope DB (gameplay)
├── data/icons/*.xml        # UpdateIcons definitions
├── icons/*.png             # imported images (ImportFiles)
├── text/en_us/*.xml        # localization (UpdateText)
└── ui/*.js                 # UIScripts (optional)
```

### `.modinfo` skeleton

```xml
<Mod id="my-mod-id" version="1" xmlns="ModInfo">
  <Properties>
    <Name>LOC_MODULE_MY_MOD_NAME</Name>
    <Description>LOC_MODULE_MY_MOD_DESCRIPTION</Description>
    <Authors>Your Name</Authors>
    <Package>MOD</Package>
  </Properties>
  <Dependencies>
    <Mod id="base-standard" title="LOC_MODULE_BASE_STANDARD_NAME"/>
  </Dependencies>
  <ActionCriteria>
    <Criteria id="always"><AlwaysMet/></Criteria>
    <Criteria id="antiquity-age"><AgeInUse>AGE_ANTIQUITY</AgeInUse></Criteria>
    <Criteria id="exploration-age"><AgeInUse>AGE_EXPLORATION</AgeInUse></Criteria>
    <Criteria id="modern-age"><AgeInUse>AGE_MODERN</AgeInUse></Criteria>
  </ActionCriteria>
  <ActionGroups>
    <ActionGroup id="my-mod-game" scope="game" criteria="always">
      <Actions>
        <UpdateDatabase><Item>data/*.xml</Item></UpdateDatabase>
        <UpdateText><Item>text/en_us/en_US_Text.xml</Item></UpdateText>
        <UpdateIcons><Item>data/icons/icons.xml</Item></UpdateIcons>
        <ImportFiles><Item>icons/my_icon.png</Item></ImportFiles>
        <UIScripts><Item>ui/my.js</Item></UIScripts>
      </Actions>
    </ActionGroup>
    <ActionGroup id="my-mod-shell" scope="shell" criteria="always">
      <Actions>...</Actions>
    </ActionGroup>
  </ActionGroups>
  <LocalizedText><File>text/en_us/en_US_Text.xml</File></LocalizedText>
</Mod>
```

Key facts (VERIFIED):

- **Two scopes.** `scope="game"` = gameplay DB; `scope="shell"` = frontend (leader/civ select,
  game setup). Content visible in both must be declared in both ActionGroups.
- Action types: `UpdateDatabase`, `UpdateText`, `UpdateIcons`, `UpdateColors`, `ImportFiles`,
  `UIScripts`, `UpdateVisualRemaps`.
- Criteria: `<AlwaysMet/>`, `<AgeInUse>AGE_*</AgeInUse>`, `<ModInUse>id</ModInUse>`; `any="true"`
  on a Criteria = OR.
- Item paths are relative to the modinfo. Most age-scoped content (civs, units, constructibles,
  progression nodes) belongs to a single age, so gate its ActionGroup with the matching age
  criteria, not `always`.

### The three-age model (VERIFIED)

Leaders persist all game; **civilizations are per-age** and the player transitions each age.
Ages: `AGE_ANTIQUITY`, `AGE_EXPLORATION`, `AGE_MODERN`.

Base civs per age:
- Antiquity: AKSUM, EGYPT, GREECE, HAN, KHMER, MAURYA, MAYA, MISSISSIPPIAN, PERSIA, ROME
- Exploration: ABBASID, CHOLA, HAWAII, INCA, MAJAPAHIT, MING, MONGOLIA, NORMAN, SONGHAI, SPAIN
- Modern: AMERICA, BUGANDA, FRENCH_EMPIRE, MEIJI, MEXICO, MUGHAL, PRUSSIA, QING, RUSSIA, SIAM

---

## 2. Localization (VERIFIED)

```xml
<Database>
  <EnglishText>
    <Row Tag="LOC_MY_THING_NAME"><Text>My Thing</Text></Row>
  </EnglishText>
</Database>
```

- Rich text: `[B]..[/B]`, `[LIST][LI]..[/LIST]`, `[icon:YIELD_CULTURE]`, `[TIP:LOC_..]..[/TIP]`.
- Yield icons / types: `YIELD_FOOD, YIELD_PRODUCTION, YIELD_GOLD, YIELD_SCIENCE, YIELD_CULTURE,
  YIELD_HAPPINESS, YIELD_DIPLOMACY` (Diplomacy = "Influence" in UI).
- Use `<InsertOrIgnore Tag="..">` when another mod may define the same string.

---

## 3. GameEffects modifiers (VERIFIED wrapper; effects vary)

Abilities, traditions, building bonuses, memento effects, crises — all attach **modifiers** written
in the `GameEffects` namespace (this compiles to the Modifiers/ModifierArguments tables; do not
write those tables raw):

```xml
<GameEffects xmlns="GameEffects">
  <Modifier id="MY_MOD_1" collection="COLLECTION_PLAYER_CITIES" effect="EFFECT_CITY_ADJUST_YIELD">
    <SubjectRequirements>
      <Requirement type="REQUIREMENT_CITY_IS_CITY"/>
    </SubjectRequirements>
    <Argument name="YieldType">YIELD_CULTURE</Argument>
    <Argument name="Amount">2</Argument>
    <Argument name="Tooltip">LOC_MY_THING_NAME</Argument>
    <String context="Preview">LOC_MY_THING_FUNCTIONAL_DESCRIPTION</String>
  </Modifier>
</GameEffects>
```

Then bind the modifier to its owner (trait/tradition/constructible/memento) via the matching
`*Modifiers` table in the game-scope DB (e.g. `<TraitModifiers>`, `<TraditionModifiers>`,
`<ConstructibleModifiers>`, `<MementoModifiers>`).

### Verified effect patterns (effect / collection / args)

| Purpose | collection | effect | args |
|---|---|---|---|
| Flat yield in all settlements | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_YIELD | YieldType, Amount |
| Yield per surplus happiness | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_YIELD_PER_SURPLUS_HAPPINESS | YieldType, Amount, Divisor |
| Yield per population | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_YIELD_PER_POPULATION | YieldType, Amount, Divisor |
| Wonder yields | COLLECTION_PLAYER_CITIES | EFFECT_ADJUST_WONDER_YIELD_CHANGE | YieldType, Amount *(UNCERTAIN args)* |
| Unit combat strength | COLLECTION_PLAYER_UNITS | EFFECT_ADJUST_UNIT_BASE_COMBAT_STRENGTH | Amount |
| Combat in friendly territory | COLLECTION_PLAYER_UNITS | EFFECT_ADJUST_UNIT_FRIENDLY_TERRITORY_COMBAT | Amount *(UNCERTAIN args)* |
| War support | COLLECTION_OWNER | EFFECT_ADJUST_WAR_SUPPORT_BONUS | Amount *(UNCERTAIN args)* |
| Trade route yields | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_TRADE_YIELD | YieldType, Amount |
| Specialist (worker) yield | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_WORKER_YIELD | YieldType, Amount |
| Constructible yields | COLLECTION_PLAYER_CITIES | EFFECT_CITY_ADJUST_CONSTRUCTIBLE_YIELD | YieldType, Amount, ConstructibleClass/Tag |
| Diplomacy agenda (AI personality) | COLLECTION_OWNER | EFFECT_DIPLOMACY_AGENDA_ON_DISPERSE_IP | see leader-mods schema-notes |

izica's modding tools expose ~700 `EFFECT_*` constants, plus `COLLECTION_*`, `REQUIREMENT_*`,
`YIELD_*`, `AGE_*`, `KIND_*`, `TAG_TRAIT_*`, `CIVILIZATION_DOMAIN_*`. Use those constant lists when
an effect you need isn't in the table above; treat the exact argument names as UNCERTAIN until
confirmed against a shipped modifier of the same effect.

---

## 4. Kinds (Types table)

Every new game object first needs a `Types` row pairing a `Type` id with a `Kind`:

```xml
<Types><Row Type="MY_OBJECT" Kind="KIND_X"/></Types>
```

Common kinds (VERIFIED where noted):
`KIND_LEADER` (V), `KIND_TRAIT` (V), `KIND_MEMENTOS` (V), `KIND_CIVILIZATION` (V),
`KIND_CONSTRUCTIBLE`, `KIND_UNIT`, `KIND_TRADITION`, `KIND_TECH`/progression nodes,
`KIND_MODIFIER` (managed by GameEffects). The non-V kinds follow the documented community pattern;
verify against `Base/modules/*` before shipping.

---

## 5. Constructibles (buildings / wonders / improvements) — PATTERN

```xml
<Types><Row Type="BUILDING_LOU_X" Kind="KIND_CONSTRUCTIBLE"/></Types>
<Constructibles>
  <Row ConstructibleType="BUILDING_LOU_X" Name="LOC_BUILDING_LOU_X_NAME"
       Description="LOC_BUILDING_LOU_X_DESCRIPTION"
       ConstructibleClass="BUILDING"  <!-- BUILDING | WONDER | IMPROVEMENT -->
       Cost="120" Age="AGE_ANTIQUITY" PopulationCost="0"/>
</Constructibles>
<Buildings>   <!-- ConstructibleClass=BUILDING/WONDER rows -->
  <Row ConstructibleType="BUILDING_LOU_X" PurchaseYield="YIELD_GOLD" />
</Buildings>
<Constructible_YieldChanges>
  <Row ConstructibleType="BUILDING_LOU_X" YieldType="YIELD_SCIENCE" YieldChange="2"/>
</Constructible_YieldChanges>
<Constructible_ValidDistricts>  <!-- where it can be built -->
  <Row ConstructibleType="BUILDING_LOU_X" DistrictType="DISTRICT_URBAN"/>
</Constructible_ValidDistricts>
```

Notes:
- WONDER: same tables, `ConstructibleClass="WONDER"`, usually `OnePerCity`/global uniqueness and a
  larger `Cost`; wonders typically carry their bonus via a `ConstructibleModifiers` → GameEffects
  modifier rather than only flat `Constructible_YieldChanges`.
- IMPROVEMENT: use `Constructible_ValidTerrains` / `Constructible_ValidBiomes` /
  `Constructible_ValidResources` instead of `Constructible_ValidDistricts`.
- **UNCERTAIN columns:** exact optional columns on `Constructibles`/`Buildings`
  (e.g. `Defense`, `Movable`, `Repairable`, `RequiredAge`) vary; copy the closest shipped row.

### Unique building (civ-specific replacement) — PATTERN

A unique building/quarter is a normal constructible plus a link making it the civ's version:

```xml
<Constructible_Replaces>
  <Row ConstructibleType="BUILDING_LOU_X" ReplacesConstructibleType="BUILDING_LIBRARY"/>
</Constructible_Replaces>
<!-- and gate availability to the civ via the civ's unlock/ItemSets, or TraitType binding -->
```

---

## 6. Units — PATTERN

```xml
<Types><Row Type="UNIT_LOU_X" Kind="KIND_UNIT"/></Types>
<Units>
  <Row UnitType="UNIT_LOU_X" Name="LOC_UNIT_LOU_X_NAME" Description="LOC_UNIT_LOU_X_DESCRIPTION"
       BaseMoves="2" BaseSightRange="2" Domain="DOMAIN_LAND"
       FormationClass="FORMATION_CLASS_LAND_COMBAT" CoreClass="CORE_CLASS_MILITARY"
       Cost="90" ZoneOfControl="true"/>
</Units>
<Unit_Stats>
  <Row UnitType="UNIT_LOU_X" Combat="30"/>   <!-- melee; RangedCombat/Bombard/Range for others -->
</Unit_Stats>
<Unit_Costs>
  <Row UnitType="UNIT_LOU_X" YieldType="YIELD_PRODUCTION" Cost="90"/>
</Unit_Costs>
<TypeTags>
  <Row Type="UNIT_LOU_X" Tag="UNIT_CLASS_INFANTRY"/>
</TypeTags>
```

- Domains: `DOMAIN_LAND`, `DOMAIN_SEA`, `DOMAIN_AIR`. Core classes: `CORE_CLASS_MILITARY`,
  `CORE_CLASS_CIVILIAN`, `CORE_CLASS_RECON`, `CORE_CLASS_SUPPORT` (names PATTERN).
- **Unique unit** = a Unit row plus a replacement link so it supersedes a base unit for one civ:
  ```xml
  <UnitReplaces><Row CivUniqueUnitType="UNIT_LOU_X" ReplacesUnitType="UNIT_WARRIOR"/></UnitReplaces>
  ```
  (table/column names UNCERTAIN — confirm against a shipped unique unit such as the Roman Legion.)
- 3D art: new units fall back to a base model unless remapped. New visual art is not safely
  moddable; use `UpdateVisualRemaps` or accept a placeholder/inherited model.

---

## 7. Progression trees — techs & civics — PATTERN

Civ VII techs live in the Antiquity/Exploration/Modern **tech** progression trees; civics live in
**culture** trees. You add a node and its unlocks:

```xml
<Types><Row Type="NODE_TECH_LOU_X" Kind="KIND_TREE_NODE"/></Types>  <!-- KIND UNCERTAIN -->
<ProgressionTreeNodes>
  <Row ProgressionTreeNodeType="NODE_TECH_LOU_X" ProgressionTree="TREE_TECH_ANTIQUITY"
       Name="LOC_NODE_TECH_LOU_X_NAME" Cost="80" />
</ProgressionTreeNodes>
<ProgressionTreeNodeUnlocks>
  <Row ProgressionTreeNodeType="NODE_TECH_LOU_X" TargetType="UNIT_LOU_X" TargetKind="KIND_UNIT"/>
</ProgressionTreeNodeUnlocks>
<ProgressionTreePrereqs>
  <Row Node="NODE_TECH_LOU_X" PrereqNode="NODE_TECH_WRITING"/>
</ProgressionTreePrereqs>
```

- Tree ids by age: `TREE_TECH_{ANTIQUITY|EXPLORATION|MODERN}`,
  `TREE_CULTURE_{ANTIQUITY|EXPLORATION|MODERN}` (PATTERN — confirm exact ids in shipped age data).
- A civic node can also unlock a **tradition** (policy card) via `ProgressionTreeNodeUnlocks`
  with `TargetKind="KIND_TRADITION"`.
- **UNCERTAIN:** exact node-Kind, prereq table name, and how the node is placed visually on the
  tree grid (`ProgressionTreeNodeColumns`/`Rows` or UI layout). Mirror a shipped node before
  shipping.

---

## 8. Traditions (policy cards) — PATTERN

Civ VII "policies" are **Traditions** slotted into government:

```xml
<Types><Row Type="TRADITION_LOU_X" Kind="KIND_TRADITION"/></Types>
<Traditions>
  <Row TraditionType="TRADITION_LOU_X" Name="LOC_TRADITION_LOU_X_NAME"
       Description="LOC_TRADITION_LOU_X_DESCRIPTION" />
</Traditions>
<TraditionModifiers>
  <Row TraditionType="TRADITION_LOU_X" ModifierId="LOU_X_TRADITION_MOD"/>
</TraditionModifiers>
```

Unlocked by a civic node (section 7). Effect via GameEffects modifier (section 3).

---

## 9. Civilizations — PATTERN (large)

Game scope (`data/`):
```xml
<Types>
  <Row Type="CIVILIZATION_LOU_X" Kind="KIND_CIVILIZATION"/>
  <Row Type="TRAIT_CIVILIZATION_LOU_X" Kind="KIND_TRAIT"/>
</Types>
<Civilizations>
  <Row CivilizationType="CIVILIZATION_LOU_X" Name="LOC_CIVILIZATION_LOU_X_NAME"
       Description="LOC_CIVILIZATION_LOU_X_DESCRIPTION" Adjective="LOC_CIVILIZATION_LOU_X_ADJECTIVE"
       StartingCivilizationLevelType="CIVILIZATION_LEVEL_FULL_CIV" RandomCityNameDepth="10"/>
</Civilizations>
<CivilizationTraits><Row CivilizationType="CIVILIZATION_LOU_X" TraitType="TRAIT_CIVILIZATION_LOU_X"/></CivilizationTraits>
<Civilization_Tags>  <!-- age + attribute -->
  <Row CivilizationType="CIVILIZATION_LOU_X" TagType="TAG_CIV_ANTIQUITY"/>
</Civilization_Tags>
<CivilizationItems>  <!-- units/buildings/civics this civ unlocks -->
  <Row CivilizationType="CIVILIZATION_LOU_X" Type="UNIT_LOU_X" Kind="KIND_UNIT"/>
</CivilizationItems>
<StartBiasTerrains><Row CivilizationType="CIVILIZATION_LOU_X" TerrainType="TERRAIN_GRASS" Score="20"/></StartBiasTerrains>
```

Shell scope (`config/`): a `<Civilizations>` row (different columns — LeaderName-style display
fields), `<CivilizationTags>` chips, and `LeaderCivilizationBias`/unlock rows pairing it with
leaders. Mirror the leader-mods `config.xml` approach.

**UNCERTAIN:** age-unlock chaining (`LegacyCivilizations` / how a civ becomes available only in its
age and via which earlier civ), and several optional columns. A civilization is the most involved
content type — copy a shipped civ folder and diff.

---

## 10. Crises — UNCERTAIN

Civ VII Modern-age crises are data-driven but **not covered by this project's verified research**.
The template here is a structural scaffold based on community discussion only. Before relying on it,
inspect the shipped `Base/modules/age-modern/data/*crisis*.xml` (or similar) for the real table and
column names. Likely involves a crisis definition table + GameEffects modifiers + localized
narrative text, gated by `<AgeInUse>AGE_MODERN</AgeInUse>`.

---

## 11. Icons (VERIFIED)

```xml
<Database><IconDefinitions>
  <Row><ID>BUILDING_LOU_X</ID><Path>fs://game/my-mod-id/icons/my_icon_256</Path><IconSize>256</IconSize></Row>
</IconDefinitions></Database>
```

- Import both `name.png` and an extensionless copy `name`; the resolver references the extensionless
  `fs://game/<mod-id>/icons/<name>` path.
- Leader portraits: `lp_hex_*` (hex) + `lp_circ_*` (circle) at 256/128/64; contexts
  `LEADER_HAPPY`, `LEADER_ANGRY`, `CIRCLE_MASK`. Icon `ID` must match the `LeaderIcon` / object id.

---

## 12. UI mods (VERIFIED for model remap; PATTERN otherwise)

`UIScripts` inject JS into the game (`scope="game"`) or frontend (`scope="shell"`). The verified
use is the leader model remap (override `LeaderModelManager.modelMap`). General UI mods import a
base-game UI module and patch/extend it. There is no supported pipeline for new 3D scenes.

---

## Known pitfalls (VERIFIED)

- XML typos in the modinfo are the #1 load failure. Check `.../Sid Meier's Civilization VII/Logs/
  Database.log`.
- Shell and game scopes are separate DBs — declare shared text/icons in both ActionGroups.
- Prefer `InsertOrIgnore` over `Row` for anything another mod might also define.
- Age-scoped content must be gated by the matching `<AgeInUse>` criteria or it won't appear.
