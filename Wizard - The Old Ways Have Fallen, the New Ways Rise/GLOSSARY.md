# 📖 Master Glossary — *Wizard: The Old Ways Have Fallen, the New Ways Rise* (《巫師：舊法已滅，新法崛起》)

> **How to use this file**:
> - This file is the **Single Source of Truth** for all character names, pronouns, titles, locations, factions, wizardry realms, runes, anomalies, and recurring terminology.
> - **Override Rule**: By default, the translator uses `Character Name` (Westernized fantasy naming for this Western sword-and-magic setting) and `Location Name`. If you fill in `English Name (optional)` or `Location English Name (optional)` with a custom value, **the translator MUST use your override everywhere in the translation**.
> - **Auto-Update Rule**: Whenever a chapter introduces any new named character, location, organization, spell/rune, or recurring magic term, automatically append it to the matching section below using the exact YAML / table structure so `build_reader.py` links it automatically.

---

## 1. Characters (人物)

### Main Cast & Early Figures

```yaml
Character Name: Ron
Chinese Name: 羅恩
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: The Transmigrator (穿越者), Pure White Light Sphere (純白光球)
Sect & Role: Resident of Town of Sis (Kingdom of Helius); former Qidian web novel author from Blue Star — Hua Country
Aliases & Forms of Address: 
  - Called "Ron" (羅恩) by townsfolk and in internal narration
Relationships: Soul transmigrated as a pure white sphere of light into the dying body of a frontier orphan/youth of the same name who succumbed to world pollution after encountering a Remnant Apparition outside town at dusk.
Speech Style & Personality: Calm, cautious, rational, and methodically analytical. Treats magic and supernatural pollution like an experimental discipline; occasionally slips into dry modern web-novel or gaming metaphors in his inner monologue (e.g., comparing his vessel to a "flesh-and-blood mecha").
```

```yaml
Character Name: Lord of Sis
Chinese Name: 西斯領主
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Lord of Sis Territory (西斯領領主)
Sect & Role: Ruler of Sis Territory, Kingdom of Helius
Aliases & Forms of Address: 
  - Referred to as "Lord of Sis" or "the Lord" (領主) by residents and patrol soldiers
Relationships: Architect of Sis Territory's unusually progressive, citizen-participatory rule-of-law system with public statutes engraved on the Central Clock Tower.
Speech Style & Personality: Benevolent yet strict about dusk curfew enforcement and containment of Evil Spirit Invasions.
```

---

## 2. Locations & Factions (地點與勢力)

```yaml
Location Name: Kingdom of Helius
Location Chinese Name: 赫琉斯王國
Location English Name (optional): 
Type: Kingdom / Realm
Notes: Human kingdom in the post-cataclysmic Wizarding World where civilization rose again three thousand years after the Great Cataclysm.
```

```yaml
Location Name: Sis Territory
Location Chinese Name: 西斯領
Location English Name (optional): 
Type: Frontier Fief / Territory
Notes: A frontier territory on the border of the Kingdom of Helius, known for its surprisingly forward-thinking rule of law and public statutes carved onto the Central Clock Tower.
```

```yaml
Location Name: Town of Sis
Location Chinese Name: 西斯鎮
Location English Name (optional): 
Type: Frontier Town
Notes: The main settlement of Sis Territory. Protected by Evil-Warding Runes carved into wooden dwellings, patrol soldiers, and strict Dusk/Dawn curfew bells.
```

```yaml
Location Name: Central Clock Tower
Location Chinese Name: 鐘樓
Location English Name (optional): 
Type: Landmark
Notes: Landmark at the heart of Town of Sis; rings the Dusk Curfew Bell and Dawn Bell and bears the territory's engraved laws.
```

```yaml
Location Name: Blue Star
Location Chinese Name: 藍星
Location English Name (optional): 
Type: Origin World
Notes: Ron's modern Earth-like homeworld (specifically Hua Country / 華國), where he worked as a web novel author before transmigrating.
```

---

## 3. Magic System, Runes & Worldbuilding Terms (超凡體系與專有名詞)

### Core Concepts & Paths

| Chinese Term | English Rendering | Notes / Usage |
| :--- | :--- | :--- |
| 巫師世界 | Wizarding World | Setting; three thousand years after a civilization-ending Great Cataclysm (大劫). |
| 舊法 | the Old Ways / Old Law | Ancient, severed wizarding/transcendent paths lost after the Great Cataclysm. |
| 新法 | the New Ways / New Law | Newly forged transcendent paths built by dissecting runes, laws, and pollution. |
| 超凡之路 | Path of Transcendence | General term for supernatural advancement beyond mortal limits. |

### Soul, Runes & Anomalies

| Chinese Term | English Rendering | Notes / Usage |
| :--- | :--- | :--- |
| 純白光球 | Pure White Sphere of Light | Ron's true post-transmigration soul/core form residing inside his vessel. |
| 神秘紋路 | Mysterious Rune Patterns | Luminous rune-like patterns forming on Ron's white light sphere. |
| 羅恩紋路 | Ron Patterns | The portion of rune patterns tied to the host's memories and bodily motor control. |
| 異色紋路 | Discolored Patterns | Foreign impurity patterns left by world pollution/anomalies that Ron learns to slide and isolate. |
| 汙染 | Pollution / Corruption | Ambient supernatural contamination lurking outside protected settlements; fatal to ordinary mortals. |
| 殘影 | Remnant Apparition | Deadly spectral anomaly wandering outside town at dusk; even glancing at one inflicts pollution. |
| 邪靈 | Evil Spirit | Malicious supernatural entities feared by townsfolk and hunted by patrol soldiers. |
| 邪靈入侵 | Evil Spirit Invasion | Possession or corruption by an Evil Spirit; patrol soldiers execute suspected victims on sight. |
| 退邪符文 | Evil-Warding Runes | Protective runes carved onto wooden houses in Town of Sis to repel supernatural threats. |
| 雜質 | Impurities | Stray foreign rune patterns from outside pollution tangled into the Ron Patterns on Ron's sphere. |
| 落幕鐘聲 | Dusk Curfew Bell | Evening bell from the Central Clock Tower signaling mandatory curfew indoors. |
| 晨鐘 | Dawn Bell | Morning bell signaling the end of nighttime curfew. |

---

## 4. Formatting & S2T Repair Notes (排版與繁簡修正備忘)

- Source `69shuba.tw` uses automated Simplified-to-Traditional conversion; verify anomalous Taiwanese vocabulary (`計程車` inside `...的士...`, `發/髮`, `幹/干`, `後/后`, `滑鼠`, `程式`, `記憶體`) against surrounding context before translating.
