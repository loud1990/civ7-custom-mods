# Civ VII Custom Mods — Template Library

Reusable **base templates** for building Civilization VII mods, extending the verified research from
[`civ7-custom-leader-mods`](../civ7-custom-leader-mods/) beyond leaders to every common content type.

Each folder in `templates/` is a complete, copy-ready mod. Duplicate it, replace the placeholder
tokens, drop it in your Mods folder, and customize.

## Templates

| Template | Kind / system | Verification |
|---|---|---|
| [`memento`](templates/memento/) | `KIND_MEMENTOS` + GameEffects | **VERIFIED** |
| [`leader`](templates/leader/) | `KIND_LEADER` + trait + agenda | **VERIFIED** |
| [`new-building`](templates/new-building/) | `KIND_CONSTRUCTIBLE` (BUILDING) | PATTERN |
| [`wonder`](templates/wonder/) | `KIND_CONSTRUCTIBLE` (WONDER) | PATTERN |
| [`unique-building`](templates/unique-building/) | constructible + `Constructible_Replaces` | PATTERN |
| [`new-unit`](templates/new-unit/) | `KIND_UNIT` | PATTERN |
| [`unique-unit`](templates/unique-unit/) | unit + `UnitReplaces` | PATTERN |
| [`tech`](templates/tech/) | tech progression-tree node | PATTERN |
| [`civic`](templates/civic/) | culture progression-tree node | PATTERN |
| [`policy-tradition`](templates/policy-tradition/) | `KIND_TRADITION` | PATTERN |
| [`civilization`](templates/civilization/) | `KIND_CIVILIZATION` (full) | PATTERN |
| [`crisis`](templates/crisis/) | Modern-age crisis scaffold | **UNCERTAIN** |
| [`ui-mod`](templates/ui-mod/) | `UIScripts` panel/patch | PATTERN |
| [`improvement`](templates/improvement/) | `KIND_CONSTRUCTIBLE` (IMPROVEMENT) | PATTERN |
| [`resource`](templates/resource/) | `KIND_RESOURCE` | PATTERN |
| [`religion`](templates/religion/) | `KIND_RELIGION` + beliefs | **UNCERTAIN** |
| [`promotion`](templates/promotion/) | `KIND_UNIT_PROMOTION` | **UNCERTAIN** |

Verification tiers are defined in [`CLAUDE.md`](CLAUDE.md). **VERIFIED** = confirmed against shipped
game files or a working community mod; **PATTERN** = documented community pattern, not directly
confirmed here; **UNCERTAIN** = structural guess, test in-game first.

## Examples

[`examples/`](examples/) contains worked mods that recreate fan-favorite content from earlier Civ
games that's **missing from Civ VII** — the Hanging Gardens, Great Library, and Colossus wonders;
the Catapult; Babylon and its Bowman unique unit; Montezuma; a Great Engineer memento; and the
Civ V Liberty policy. See [`examples/README.md`](examples/README.md) for the full list and origins.

## Quickstart — installing a mod in your game

This is for **players** who just want to drop one of these mods into Civilization VII. A mod is a
single folder containing a `.modinfo` file (plus `data/`, `text/`, etc.). Installing one means
copying that folder into the game's `Mods/` directory, then enabling it from the in-game menu.

1. **Get the mod folder.** Grab any folder from [`generated/`](generated/),
   [`examples/`](examples/), or a customized [`templates/`](templates/) copy. Download or clone this
   repo first:
   ```bash
   git clone https://github.com/loud1990/civ7-custom-mods.git
   ```
2. **Find your game's `Mods/` folder** (created the first time you run the game — make it yourself if
   it's missing). Paths differ per OS — see below.
3. **Copy the whole mod folder** into `Mods/`. After copying you should have, for example,
   `Mods/petra/petra.modinfo` — the `.modinfo` must sit directly inside its own folder, not loose.
4. **Launch the game**, open **Main Menu → Additional Content → Mods**, find the mod, and toggle it
   **on**. Restart if prompted.
5. **Start a new game** to see the content. If a mod doesn't appear or load, check `Logs/Database.log`
   in the same `Firaxis Games`/`Civilization VII` directory for errors.

> Mods only load from a correctly named folder containing a valid `.modinfo`. If you downloaded a ZIP,
> extract it first and copy the *inner* folder (the one with the `.modinfo`), not the ZIP itself.

### Linux (Steam Play / Proton)

The game runs under Proton, so its files live inside the Steam compatibility prefix. The `Mods` folder:

```
~/.steam/steam/steamapps/compatdata/1295660/pfx/drive_c/users/steamuser/AppData/Local/Firaxis Games/Sid Meier's Civilization VII/Mods/
```

`1295660` is Civ VII's Steam App ID. If you installed Steam via Flatpak, the base path is instead
`~/.var/app/com.valvesoftware.Steam/.steam/steam/...`. Copy a mod in with:

```bash
# create the Mods folder if it doesn't exist yet, then copy
CIV7_MODS="$HOME/.steam/steam/steamapps/compatdata/1295660/pfx/drive_c/users/steamuser/AppData/Local/Firaxis Games/Sid Meier's Civilization VII/Mods"
mkdir -p "$CIV7_MODS"
cp -r generated/wonder/petra "$CIV7_MODS"/
```

### Windows

The `Mods` folder lives under your user's `AppData\Local`:

```
%LOCALAPPDATA%\Firaxis Games\Sid Meier's Civilization VII\Mods\
```

Paste that path into the File Explorer address bar (it expands `%LOCALAPPDATA%` automatically), or
open **Run** (`Win+R`) and paste it. Create the `Mods` folder if it isn't there, then copy the mod
folder in. PowerShell equivalent:

```powershell
$civ7Mods = "$env:LOCALAPPDATA\Firaxis Games\Sid Meier's Civilization VII\Mods"
New-Item -ItemType Directory -Force -Path $civ7Mods | Out-Null
Copy-Item -Recurse generated\wonder\petra $civ7Mods\
```

### macOS

The `Mods` folder is in your user Library (hidden by default — in Finder use **Go → Go to Folder…**
and paste the path):

```
~/Library/Application Support/Civilization VII/Mods/
```

Terminal equivalent:

```bash
CIV7_MODS="$HOME/Library/Application Support/Civilization VII/Mods"
mkdir -p "$CIV7_MODS"
cp -r generated/wonder/petra "$CIV7_MODS"/
```

## How to use a template

1. Copy the folder, e.g. `cp -r templates/new-building mymods/my-granary`.
2. Pick a unique mod id and content prefix. Replace the placeholder tokens everywhere:
   - `lou-<type>-template` → your mod id (lowercase-hyphenated, folder name + modinfo `id`)
   - `LOU_TEMPLATE` → your object suffix (UPPER_SNAKE), e.g. `BUILDING_MY_GRANARY`
   - `LOC_LOU_*` localization tags and their English text in `text/en_us/en_US_Text.xml`
   ```bash
   grep -rl 'LOU_TEMPLATE\|lou-.*-template' my-granary   # find everything to change
   ```
3. Rename the `.modinfo` file to match your new mod id.
4. Validate: `python scripts/validate_templates.py my-granary`.
5. Install (see below), enable in **Main Menu → Additional Content → Mods**, and check
   `Logs/Database.log` for errors.

## Install paths

- **Windows:** `%LOCALAPPDATA%\Firaxis Games\Sid Meier's Civilization VII\Mods\`
- **macOS:** `~/Library/Application Support/Civilization VII/Mods/`
- **Linux/Proton:** `~/.steam/steam/steamapps/compatdata/1295660/pfx/drive_c/users/steamuser/AppData/Local/Firaxis Games/Sid Meier's Civilization VII/Mods/`

## Reference

- [`docs/civ7-schema-reference.md`](docs/civ7-schema-reference.md) — condensed working schema.
- Authoritative sources: official data mirror `mateicanavra/civ7-official-resources`, working
  community mod `Stealcannon977/CIV7leader-mod`, izica modding-tools constant lists. See the
  leader-mods project's `research/` for full notes.

## Repo layout

## Generated library

[`generated/`](generated/) holds **170 ready-made mods — 10 of each of the 17 types** — produced by
[`scripts/generate_mods.py`](scripts/generate_mods.py) from curated specs of classic Civ content
(Petra, the Immortal, Gandhi, Babylon-era civs, Civ V policy trees, the Sphinx and Ziggurat,
Buddhism, the Shock/Drill promotions, and more). Regenerate or extend them by editing
[`scripts/mod_specs.py`](scripts/mod_specs.py). See [`generated/README.md`](generated/README.md).

## Development

```bash
pip install -e ".[dev]"          # ruff + pytest
ruff format scripts/ tests/      # format
ruff check scripts/ tests/       # lint
pytest                           # 29 tests: helpers, spec counts, generation, validator
python scripts/validate_templates.py templates/* examples/* generated/*/*
```

## Repo layout

```
docs/                 schema reference
templates/<type>/     one copy-ready base mod per content type, each with its own README
examples/<name>/      worked mods recreating classic Civ content missing from Civ VII
generated/<type>/     170 generated mods (10 per type) from scripts/mod_specs.py
scripts/              validate_templates.py + generate_mods.py + mod_specs.py
tests/                pytest suite (generator + validator)
pyproject.toml        ruff + pytest config
PROGRESS.md           build log
```
