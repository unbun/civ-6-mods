# Findings

Notes on what was wrong with the shipped maps and why each fix works. Useful
context if a future base-mod update breaks something, or if you want to make
further changes.

## `.Civ6Map` files are SQLite databases

Every `.Civ6Map` is a plain SQLite 3 database. You can open one with any
SQLite browser, or with Python's built-in `sqlite3`. Relevant tables:

| Table | Contents |
|---|---|
| `Map` | Width, Height, WrapX, MapSizeType |
| `Plots` | One row per tile: terrain type, continent, impassable flag |
| `PlotFeatures` / `PlotResources` / `PlotRivers` / `PlotCliffs` | Terrain detail |
| `StartPositions` | Plot index, Type (`LEADER` or `CIVILIZATION`), Value |
| `Players` | The player roster: civ, leader, agenda, colour, human/AI |
| `MapAttributes` | Ruleset, MapScript |
| `MetaData` | DisplayName, AppVersion, `IsBasic` flag |

Editing these directly is far more reliable than round-tripping a map through
World Builder, which tends to drop custom civilization references when the
mod's ruleset isn't active.

## Why TSL Westeros wouldn't load

`GSWesterosStandard.Civ6Map` compared against the working
`GSWesterosEssosHuge.Civ6Map`:

| | TSL Westeros | Westeros & Essos |
|---|---|---|
| Plots | 3,600 (45×80) | 9,951 (107×93) |
| StartPositions | 48 | 61 |
| Players rows | 54 | 61 |
| Players content | every row `RANDOM`/`RANDOM` | real civs, leaders, agendas |

The terrain was fine — 503 features, 263 resources, 442 rivers, 61 cliffs,
no out-of-bounds start plots. The problem was the roster: 48 start positions
bound to named leaders, against 54 player slots that named nobody, and a
count mismatch on top.

**The fix:** clear the `Players` table entirely and set `IsBasic = 1` in
`MetaData`. That hands roster control to the setup screen while leaving the
`StartPositions` table intact, so leaders still land on their proper tiles.
This was chosen over filling the roster in — a populated roster loads, but
locks the player list the same way Westeros & Essos is locked.

## Why the city-state count was locked

From the base mod's `ACoIaF_GS_Config.xml`:

```xml
<Row Domain="{e769d0ed-...}Maps/GSWesterosStandard.Civ6Map"
     MapSizeType="MAPSIZE_STANDARD"
     MinPlayers="2" MaxPlayers="19" DefaultPlayers="10"
     MinCityStates="25" MaxCityStates="25" DefaultCityStates="25"/>
```

`MinCityStates` equals `MaxCityStates`, so there's no range to drag and the
control greys out. Westeros & Essos is the same with 42.

Note the `MapDomainOverrides` block in that file points each map's `MapSize`
parameter at a domain keyed on the map's own file path. **This means the
`MapSizeType` stored inside the `.Civ6Map` is ignored** for these maps — the
bounds come entirely from the config XML. Changing the size tag inside the
map file does nothing.

**The fix:** `SetupUnlock.xml` uses an `<Update>` to separate min from max on
both stock maps. `MapConfig.xml` declares a fresh `MapSizes` row for the
Fixed map with the range built in from the start.

## Leaders sharing a civilization

Each has a distinct start tile, so duplicates don't collide:

| Civilization | Leaders | Start tiles (x, y) |
|---|---|---|
| Baratheon | Renly, Robert, Joffrey, Stannis | (26,21) Storm's End · (21,26) King's Landing · (21,27) · (29,30) Dragonstone |
| Stark | Jon Snow, Eddard, Robb | (19,52) · (16,60) · (17,60) |
| Lannister | Cersei, Tywin | (5,26) · (5,30) — both at Casterly Rock, not King's Landing |
| Greyjoy | Balon, Euron | (6,38) · (7,42) |
| Arryn | Jon Arryn, Petyr | (23,39) · (25,45) |

"No Duplicate Civilizations" would prevent these from appearing together, so
leave it off.

## Natural wonders

The map has exactly one: `FEATURE_ISLE_O_FACES`. It also has one volcano and
three geothermal fissures, but those are ordinary terrain features.

Wonders on a World Builder map **do not spawn randomly**. Whatever sits in
`PlotFeatures` is what you get every game, and the natural wonders slider in
setup does nothing. `FEATURE_MOTHER_OF_MOUNTAINS` appears on one of the other
maps in the pack, so the base mod defines at least two custom wonders.

Adding more would mean inserting rows into `PlotFeatures` — straightforward
for single-tile wonders, but multi-tile ones need correct adjacency or they
fail to render.

## Missing leader pool controls

Advanced-setup parameters are declared per ruleset. The base game declares
`LeaderPool1` and `LeaderPool2` three times over — once each for
`RULESET_STANDARD`, `RULESET_EXPANSION_1` and `RULESET_EXPANSION_2` — pointing
each at that ruleset's own player domain.

`RULESET_ACOIAF_2` declares only nine parameters and these two aren't among
them, so the controls disappear.

**The fix:** `LeaderPool.xml` re-declares both rows against
`RULESET_ACOIAF_2`, pointed at the mod's `ACoIaF_GS_Ruleset_Players` domain.
Everything else is copied verbatim from the base game's Expansion 2 rows.

The one uncertain detail is the domain prefix — the base game writes
`Players:Expansion2_Players`, but the mod refers to its own domain without a
prefix elsewhere in its config. If the pickers appear but list nothing, drop
the `Players:` prefix. There's a comment in the file saying so.

## Still outstanding

- The **WotFK scenario** is broken; the base mod's author has it flagged for
  a future version and hasn't fixed it yet.
- The **leader UI panel** lists every mod-added wonder, making it unwieldy.
- **Night King multiplayer desync** — documented by the author as a known
  issue in the mod's own Lua. Exclude him via the leader pool pickers rather
  than expecting a fix.
