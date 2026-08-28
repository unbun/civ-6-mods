# ACoIaF Westeros Fixes

Companion mods for **A Civ of Ice and Fire** (Civ VI, Gathering Storm), for
playing True Start Location Westeros in multiplayer.

| Mod | Does |
|---|---|
| `ACoIaF_Westeros_TSL_Fixed` | Adds a working TSL Westeros map with adjustable city-state and player counts |
| `ACoIaF_GS_Setup_Unlock` | Unlocks the locked city-state counts on the two stock maps, including Westeros & Essos |
| `ACoIaF_GS_Leader_Pool` | Restores the Advanced Setup leader pool pickers |

Nothing here touches the Steam workshop folder, so mod updates can't revert
it. The base mod isn't redistributed — you subscribe to it through Steam.

Background on what was broken and why each fix works:
[`docs/findings.md`](docs/findings.md).

## Install

Requires Civ VI with **Gathering Storm**.

**1.** Subscribe to [the base mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3688662628)
(2.18 GB). Launch Civ VI, wait at the main menu for the download, quit.

**2.** Copy the three folders from `mods/` into:

```
Documents\My Games\Sid Meier's Civilization VI\Mods\
```

Each sits directly in `Mods\` with its `.modinfo` at the top of its own
folder. If you end up with `Mods\ACoIaF_Westeros_TSL_Fixed\ACoIaF_Westeros_TSL_Fixed\`,
move the inner folder up one level.

**3.** In **Additional Content → Mods**, enable **ACoIaF**, **ACoIaF GS**,
**ACoIaF - Westeros TSL (Fixed)**, **ACoIaF GS - Setup Unlock** and
**ACoIaF GS - Leader Pool**. Disable everything else for the first test, then
restart the game.

**4.** Click **Export Mod ID's** and compare with the other player. The lists
must match — mismatched mods are the top cause of desync.

**5.** Set ruleset to **ACoIaF GS Ruleset** and map to
**Westeros - TSL (Fixed)**. City-states are a slider (0–25, default 8);
players 2–19, default 6.

Leave **"No Duplicate Civilizations" off** — Robert, Joffrey, Renly and
Stannis are all Baratheon, and Eddard, Robb and Jon Snow are all Stark, but
each has their own start tile.

## Notes

- **Both players need identical mods**, including leader pool selections.
- Leader pool pickers live under **Advanced Setup → Map Options**. They work
  by exclusion — tick a leader to keep them out of RANDOM draws. Worth
  excluding the Night King in multiplayer; the base mod has a documented
  desync affecting his snow-tile bonuses.
- Don't enable Pouakai's Gold Resource mod — texture conflict with the base pack.
- **Untitled Map Mod** entries and `LOC_MOD_ACOIAF_CIVS_TEASER` descriptions
  are cosmetic quirks of the base pack. Ignore them.
- If you previously overwrote `GSWesterosStandard.Civ6Map` in the workshop
  folder, restore the original. The **(Fixed)** entry replaces it.
- Slider bounds are in `ACoIaF_Westeros_TSL_Fixed/Config/MapConfig.xml`.

## Troubleshooting

| Symptom | Cause |
|---|---|
| No ACoIaF ruleset | Mods not enabled, or Gathering Storm missing |
| No "(Fixed)" map | Wrong ruleset, or doubled folder in step 2 |
| City-states locked | Setup Unlock not loading — check folder layout |
| Leader pickers empty | Domain prefix — see the comment in `LeaderPool.xml` |
| Can't join lobby | Mod lists differ (step 4) |
| Random starts | Wrong map selected |

For logs, set `LoggingEnabled = 1` in `AppOptions.txt` (same Documents
folder), reproduce, then read `Logs\Database.log` and `Logs\Modding.log`.

## Credits

A Civ of Ice and Fire by **RustableDoor201**, branched from **Decamatus**.
A Song of Ice and Fire is owned by George R. R. Martin; Game of Thrones by
HBO. Fan-made fixes only, shared between players who subscribe to the base
mod.
