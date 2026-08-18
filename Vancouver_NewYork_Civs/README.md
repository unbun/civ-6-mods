# Vancouver and New York Civilizations

A Civilization VI mod adding two custom civilizations: **Vancouver** (led by Roberto Luongo) and **Upstate New York** (led by Alexander Hamilton).

---

## Setup (macOS)

1. Locate your Civ 6 Mods folder:
   ```
   ~/Library/Application Support/Sid Meier's Civilization VI/Mods/
   ```

2. Copy the entire `Vancouver_NewYork_Civs` folder into the Mods directory.

3. Launch Civilization VI.

4. From the main menu, go to **Additional Content** > **Mods**.

5. Enable **Vancouver and New York Civilizations**.

6. Start a new game - both civilizations will appear in the leader selection screen.

---

## Setup (Windows)

1. Locate your Civ 6 Mods folder:
   ```
   C:\Users\<YourUsername>\Documents\My Games\Sid Meier's Civilization VI\Mods\
   ```

2. Copy the entire `Vancouver_NewYork_Civs` folder into the Mods directory.

3. Launch Civilization VI.

4. From the main menu, go to **Additional Content** > **Mods**.

5. Enable **Vancouver and New York Civilizations**.

6. Start a new game - both civilizations will appear in the leader selection screen.

### Optional: 2D Leader Portraits

For custom 2D leader portraits in diplomacy screens, install the [Civ6-PK UI Framework](https://steamcommunity.com/workshop/filedetails/?id=3417070280) from the Steam Workshop. This framework allows mods to display 2D leader images instead of requiring full 3D models.

---

## Upstate New York (Alexander Hamilton)

### Civilization Ability: Empire State
- [ ] Capital cannot have excess happiness
- [x] Second city receives a free Monument
- [ ] +50% Production towards Canal districts in second city
- [x] Second city receives +3 Great Work slots

### Leader Ability: The Federalist Papers
- [x] Free boosts to Writing, Apprenticeship, and Printing technologies
- [x] Free boosts to Political Philosophy, Recorded History, Humanism, Ideology, and Suffrage civics

### Unique Unit: Sal the Mule (replaces Trader)
- [x] +2 Movement when starting on a River tile
- [x] Domestic trade routes provide +3 Gold

### Unique Unit: Knicks Fan (replaces Catapult)
- [x] +1 Range (3 total, vs Catapult's 2)
- [x] 53% reduced upgrade cost
- [x] Unit icons (all sizes)

### Unique Building: The Egg (replaces Art Museum)
- [x] +2 Culture
- [x] +1 Citizen slot
- [x] +1 Great Writer, Great Artist, and Great Musician points per turn
- [x] 2 Great Works of Art slots
- [x] Building icons (all sizes)

### Other Features
- [x] Civilization icons (all sizes)
- [x] Leader icons (all sizes)
- [x] Custom colors (Blue and Orange)
- [x] City names (Albany, New York City, Buffalo, Rochester, Syracuse, etc.)
- [x] Start bias: Rivers (Tier 1), Plains (Tier 2), Floodplains (Tier 3)
- [x] Leader quote
- [x] AI agenda (Standing Army)
- [ ] 3D Leader model (requires ModBuddy)
- [ ] Leader diplomacy portrait (requires Civ6-PK UI Framework integration)
- [ ] Custom music

---

## Vancouver (Roberto Luongo)

### Civilization Ability: Beautiful British Columbia
- [x] +2 Culture in all cities
- [x] +2 Gold in all cities
- [x] +1 Appeal in all cities
- [x] -2 Housing in all cities (penalty)
- [ ] +100% Tourism from Ski Resorts (modifier needs refinement)
- [ ] +100% Tourism from Seaside Resorts (modifier needs refinement)
- [ ] +100% Tourism from National Parks (modifier needs refinement)

### Leader Ability: Captain from the Crease
- [x] +5 Combat Strength when defending (all units)
- [x] +10 HP heal per turn for cities

### Unique Unit: Canucks Fan (replaces Warrior)
- [x] 20 Combat Strength (vs Warrior's 20)
- [x] +2 Combat Strength bonus
- [x] Unit icons (all sizes)
- [ ] Pillages own city when garrisoned after losing combat (requires Lua scripting)

### Unique Improvement: Totem Pole
- [x] Unlocked with Sailing
- [x] +1 Food, +1 Production, +1 Gold, +1 Culture
- [x] +1 Appeal
- [x] +1 Culture adjacency bonus from Forests
- [x] Bonus yields from civics (Feudalism, Mercantilism, Conservation, Globalization)
- [x] Tourism from Appeal after Conservation
- [x] Improvement icons (all sizes)

### Other Features
- [x] Civilization icons (all sizes)
- [x] Leader icons (all sizes)
- [x] Custom colors (Blue and Green)
- [x] City names (Vancouver, Burnaby, North Vancouver, Richmond, Surrey, etc.)
- [x] Start bias: Coast (Tier 2), Forest (Tier 2), Rivers (Tier 2), Mountains (Tier 3-4)
- [x] Leader quote
- [x] AI agenda (Explorer)
- [ ] 3D Leader model (requires ModBuddy)
- [ ] Leader diplomacy portrait (requires Civ6-PK UI Framework integration)
- [ ] Custom music

---

## Known Issues

- **Diplomacy Screen**: Custom leaders show a fallback leader (e.g., Cleopatra) in diplomacy screens. This is a limitation without 3D models or Civ6-PK UI Framework integration.
- **Leader Loading Screen**: Uses 2D portraits instead of animated 3D models.
