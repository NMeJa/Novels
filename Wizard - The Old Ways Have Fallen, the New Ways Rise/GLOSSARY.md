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
Sect & Role: Resident of Town of Sis (Kingdom of Helius); former programmer and side-job Qidian web novel author from Blue Star — Hua Country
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
Sect & Role: Ruler of Sis Territory, Kingdom of Helius; the territory's sole High-Rank Knight
Aliases & Forms of Address: 
  - Referred to as "Lord of Sis" or "the Lord" (領主) by residents and patrol soldiers
  - Addressed as "Lord Sis" / "His Lordship" (領主大人) by Pierce and "Father" (父親) by Waynes and Foss
  - Personal name: Praegus (普雷格斯), revealed in Chapter 109
Relationships: Father of Waynes and Foss; architect of Sis Territory's unusually progressive, citizen-participatory rule-of-law system with public statutes engraved on the Central Clock Tower. Bedridden for five years in an unlit inner chamber of Fort Sis after overdrawing his Life Energy to spearhead the defense against the sudden Aberrant Beast Invasion surge.
Speech Style & Personality: Publicly benevolent and strict about dusk curfew enforcement and rule of law; in private, speaks from darkness in a labored, rusted-iron voice and urgently demands priority resources for youths with High-Rank Knight potential, even at the risk of appearing unfair.
```

```yaml
Character Name: Dalian
Chinese Name: 達利安
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Local boy in Town of Sis (Kingdom of Helius)
Aliases & Forms of Address: 
  - Called "Dalian" (達利安)
Relationships: Local rival/bully to the original Ron; goaded him into trying to spend the night outside town. Has a hot-tempered father and crushes on Leah.
Speech Style & Personality: Brash, loud-mouthed, and stubborn, with a boy's pride in knowing the territory's statutes; easily cowed by the threat of flogging and his father's temper.
```

```yaml
Character Name: Leah
Chinese Name: 莉雅
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: 
Sect & Role: Local girl in Town of Sis (Kingdom of Helius)
Aliases & Forms of Address: 
  - Called "Leah" (莉雅)
Relationships: Daughter of Uncle Jason (a towering member of the Territory Guard) and Aunt Mary. Her family was once saved from Aberrant Beasts by Ron's father; deeply grateful and openly fond of Ron.
Speech Style & Personality: Gentle, warm, and proactive with her affection. Half a head taller than Ron; regarded as a great beauty by local boys.
```

```yaml
Character Name: Uncle Willy
Chinese Name: 威利大叔
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Patrol soldier in Town of Sis
Aliases & Forms of Address: 
  - Referred to as "Uncle Willy" (威利大叔) by Ron
Relationships: Town patrolman who saw Ron returning with firewood on the day of his transmigration.
Speech Style & Personality: Familiar local watchman.
```

```yaml
Character Name: Uncle Jason
Chinese Name: 傑森大叔
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of the Territory Guard (Sis Territory); Formal Knight (condensed a Life Seed two years prior)
Aliases & Forms of Address: 
  - Referred to as "Uncle Jason" (傑森大叔 / 傑森叔叔) by Ron, and "Jason" (傑森) in narration
Relationships: Leah's father and Aunt Mary's husband; towering Guard warrior whose family was once saved from Aberrant Beasts by Ron's father. Trained in the same apprentice batch as Head Instructor Arnold.
Speech Style & Personality: Protective and imposing veteran of the Territory Guard who looks out for Ron.
```

```yaml
Character Name: Aunt Mary
Chinese Name: 瑪麗嬸嬸
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: 
Sect & Role: Resident of Town of Sis (Kingdom of Helius)
Aliases & Forms of Address: 
  - Referred to as "Aunt Mary" (瑪麗嬸嬸 / 瑪麗大嬸) by Ron
Relationships: Leah's mother and Uncle Jason's wife; her family was once saved from Aberrant Beasts by Ron's father.
Speech Style & Personality: Warm neighborly figure to Ron.
```

```yaml
Character Name: Herro
Chinese Name: 赫羅
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Former Territory Guard member (deceased)
Aliases & Forms of Address: 
  - Referred to as "Herro" (赫羅) by Uncle Jason
Relationships: Father of the original Ron. Saved Uncle Jason's family from Aberrant Beasts; died five years prior fighting Aberrant Beasts in battle, witnessed by Territory Guard members including Uncle Jason and many ordinary townsfolk.
Speech Style & Personality: Remembered by Uncle Jason as talented enough to have potentially become a High-Rank Knight had he lived.
```

```yaml
Character Name: Foss
Chinese Name: 福斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Young Master Foss (福斯少爺)
Sect & Role: Second son of the Lord of Sis; young noble overseeing Territory Guard recruitment in Sis Territory
Aliases & Forms of Address: 
  - Referred to as "Young Master Foss" (福斯少爺) by Uncle Jason, the castle steward, and Ron
  - Introduces himself simply as "Foss" (福斯) to incoming recruits
Relationships: Second son of the Lord of Sis; younger brother of Waynes.
Speech Style & Personality: Wears gleaming silver armor without a helmet; brief, authoritative, and lets Chief Instructor Pierce handle drill commands directly.
```

```yaml
Character Name: Corbett
Chinese Name: 科貝特
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Commander of the Territory Guard (領地衛隊統領)
Sect & Role: Commander of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Corbett" (科貝特)
Relationships: Serves under Foss and the Lord of Sis alongside Deputy Commander Popescu and Chief Instructor Pierce.
Speech Style & Personality: Booming, crisp military formality.
```

```yaml
Character Name: Popescu
Chinese Name: 波佩斯庫
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Deputy Commander of the Territory Guard (領地衛隊副統領)
Sect & Role: Deputy Commander of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Popescu" (波佩斯庫)
Relationships: Serves under Commander Corbett and Foss in the Territory Guard.
Speech Style & Personality: Disciplined and formal knight officer.
```

```yaml
Character Name: Pierce
Chinese Name: 皮爾斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Chief Instructor of the Territory Guard (領地衛隊首席教官)
Sect & Role: Chief Instructor of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Pierce" (皮爾斯)
Relationships: Directly drills incoming Territory Guard knight apprentices under Foss's authority.
Speech Style & Personality: Harsh, exacting drillmaster ("You're the worst batch of apprentices I've ever trained!"); tests endurance and formation discipline on horseback without abandoning lagging recruits completely.
```

```yaml
Character Name: Justin
Chinese Name: 賈斯廷
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Local youth in Town of Sis; incoming Knight Apprentice of the Territory Guard; member of the Bloodfire Squad
Aliases & Forms of Address: 
  - Called "Justin" (賈斯廷) by Ron and in narration
Relationships: Lives three or four streets away from Ron; two or three years older than him. His father is a Formal Knight. Not close friends day to day, but acquainted by name; enters Fort Sis's Inheritance Chamber in the same second batch as Ron.
Speech Style & Personality: Friendly and considerate; checks on Ron after the Inheritance Chamber and offers to help steady him without prying too hard.
```

```yaml
Character Name: Waynes
Chinese Name: 韋恩斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Young Master Waynes (韋恩斯少爺), Deputy Commander of the Territory Guard (領地衛隊副統領), Chief Military Judge (首席軍法官)
Sect & Role: Eldest son of the Lord of Sis; Deputy Commander of the Territory Guard and Chief Military Judge of Sis Territory
Aliases & Forms of Address: 
  - Referred to as "older brother" (大哥) by Foss, "Young Master Waynes" (韋恩斯少爺) by Knight Apprentices, and "Waynes" (韋恩斯) in narration
Relationships: Eldest son of the Lord of Sis and older brother of Foss.
Speech Style & Personality: Wears full armor; brooding, unapproachable, terse, and brisk, carrying the stern presence of a Military Judge—far less approachable than Foss.
```

```yaml
Character Name: Page
Chinese Name: 派格
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Deputy Commander (副統領)
Sect & Role: Deputy Commander of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Deputy Commander Page" (派格副統領) by Waynes
Relationships: Serves under the Lord of Sis and Waynes; personally leads patrols on the south side of Town of Sis.
Speech Style & Personality: Not yet seen directly; trusted with leading southern patrol defenses.
```

```yaml
Character Name: Kale
Chinese Name: 卡雷
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Local youth in Town of Sis; incoming Knight Apprentice of the Territory Guard; member of the Bloodfire Squad
Aliases & Forms of Address: 
  - Called "Kale" (卡雷) by Justin and Ron
Relationships: Like Ron, his father died in the Aberrant Beast Invasion battle five years prior. Acquainted with Justin; immediately welcomes Ron with a generous serving of boiled meat while assigned to distribute food at the training ground. Forms the Bloodfire Squad alongside Justin, Dimi, Pat, and Ron.
Speech Style & Personality: Warm, straightforward, and quick to offer camaraderie; possesses an unusually sharp sensitivity to physical strength.
```

```yaml
Character Name: Dimi
Chinese Name: 迪米
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Local youth in Town of Sis; incoming Knight Apprentice of the Territory Guard; member of the Bloodfire Squad
Aliases & Forms of Address: 
  - Called "Dimi" (迪米) by Kale
Relationships: Close friend of Kale, Pat, and Justin; lost a relative to Aberrant Beasts. Looked out for by Pat's mother (a Formal Knight) alongside Kale.
Speech Style & Personality: Skinny like Ron used to be, yet surprisingly strong. Less standout in direct combat than in tracking and perception, so he deliberately focuses on lookout and sentry duties while playing a supporting role in fights.
```

```yaml
Character Name: Pat
Chinese Name: 帕特
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Local youth in Town of Sis; incoming Knight Apprentice of the Territory Guard; member of the Bloodfire Squad
Aliases & Forms of Address: 
  - Called "Pat" (帕特) by Kale
Relationships: Close friend of Kale, Dimi, and Justin. His father fell in battle when he was very young; his mother is a Formal Knight who looked out for Kale and Dimi over the years.
Speech Style & Personality: Quiet and observant; shares silent understanding with Justin regarding Knight Squad sizing and Battle Formations.
```

```yaml
Character Name: Morris
Chinese Name: 莫里斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Instructor Morris (莫里斯教官)
Sect & Role: Instructor of the Territory Guard (Sis Territory); High-Rank Knight (secretly advanced from Mid-Rank Formal Knight during the Gnarlwood Forest battle in Ch. 64–66); dedicated instructor assigned to the Bloodfire Squad for their three-month training
Aliases & Forms of Address: 
  - Addressed as "Instructor Morris" (莫里斯教官) by Ron and the squad
Relationships: Assigned to drill the Bloodfire Squad (Ron, Justin, Kale, Dimi, and Pat) for three months before they formally join the Territory Guard and begin garrison duty. Has a young daughter (mentioned in Ch. 83; jokes that he had hoped to matchmake her with Ron in a few years).
Speech Style & Personality: Switches abruptly between easygoing smiles and dead-serious military discipline; blunt, practical, and willing to reward recruits who finish ahead of schedule with a trip outside Sis Territory's borders.
```

```yaml
Character Name: Aunt Lishan
Chinese Name: 利珊大嬸
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: 
Sect & Role: Kitchen attendant / cook at the West Clock Tower Training Ground (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Aunt Lishan" (利珊大嬸) by Kale
Relationships: Lets Kale take home leftover meat from the training ground so he can feed his growing younger siblings.
Speech Style & Personality: Not yet seen directly; kindly and sympathetic toward Kale's family circumstances.
```

```yaml
Character Name: Arnold
Chinese Name: 阿諾德
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Head Instructor of the Apprentices (學徒總教官)
Sect & Role: Senior instructor of the Territory Guard (Sis Territory) overseeing collective Knight Apprentice drills at the West Clock Tower Training Ground
Aliases & Forms of Address: 
  - Addressed as "Instructor" (教官) or "Head Instructor Arnold" (阿諾德總教官) by apprentices and "Captain" (隊長) by Leland and fellow instructors
Relationships: Commands fellow instructors such as Leland at the West Clock Tower Training Ground. Was in the same apprentice batch as Uncle Jason, advanced to Formal Knight earlier, and earned numerous battle honors; keeps a horn from an extraordinarily powerful Aberrant Beast as a war trophy.
Speech Style & Personality: Stern, uncompromising, and coldly decisive when enforcing discipline; keeps an Aberrant Beast's horn (a slate-gray cone-shaped object) in a wooden box to shock defiant apprentices into taking soldierhood seriously.
```

```yaml
Character Name: Leland
Chinese Name: 利蘭
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Territory Guard instructor (Sis Territory) serving under Arnold
Aliases & Forms of Address: 
  - Called "Leland" (利蘭) by Arnold
Relationships: Serves under Arnold at the West Clock Tower Training Ground.
Speech Style & Personality: Burly and hesitant to retrieve Arnold's eerie wooden box, yet immediately obeys under Arnold's chilling stare.
```

```yaml
Character Name: Laurie
Chinese Name: 勞瑞
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain of the Ninth Squad (第九小隊隊長)
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory); captain of the Ninth Squad in the Recruit Training Camp
Aliases & Forms of Address: 
  - Called "Laurie" (勞瑞) by Ron
Relationships: Commands the Ninth Squad during the Blackstone Outpost field training exercise; coordinates defensive plans with Ron.
Speech Style & Personality: Direct, decisive, and pragmatic; immediately shares their squad's defensive-counterattack plan behind the palisade.
```

```yaml
Character Name: Milo
Chinese Name: 米洛
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory); squad captain during the Blackstone Outpost field training exercise
Aliases & Forms of Address: 
  - Called "Milo" (米洛) by Ron
Relationships: Leads one of the apprentice squads fighting outside Blackstone Outpost alongside Ron's Bloodfire Squad and Laurie's Ninth Squad.
Speech Style & Personality: Decisive in committing to the sortie, yet cautiously asks who will take point when danger rises.
```

```yaml
Character Name: Brandon
Chinese Name: 布蘭登
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Instructor of the Territory Guard (Sis Territory); Formal Knight
Aliases & Forms of Address: 
  - Called "Brandon" (布蘭登) by Morris
Relationships: Old friend and fellow apprentice instructor alongside Morris (appeared unnamed in Ch. 46). Refused an invitation to join the Malin Merchant Guild because his family remains in Sis Territory and he wants the southern Aberrant Beast source eradicated first.
Speech Style & Personality: Loyal to his family, nosy about Morris's confidential southern reconnaissance mission, and keeps his word to protect his own source (Marin).
```

```yaml
Character Name: Marin
Chinese Name: 瑪林
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of Morris's knight squad (Territory Guard, Sis Territory)
Aliases & Forms of Address: 
  - Called "Marin" (瑪林) by Morris
Relationships: Squadmate under Morris who broke his promise of secrecy and leaked news of discovering the Aberrant Beast source to Brandon. Owes Morris several vials of *Fire-Kindling Potion*.
Speech Style & Personality: Blunt and envious—complains openly in Gnarlwood Forest about wishing he had saved his merit for a Transcendent Weapon instead of *Fire-Kindling Potions*, yet promises to repay Morris out of upcoming emergency-muster allowances. Morris considers him unreliable and resolves to expel or demote him to reserve after learning of his breach of oath, noting his poor recent state from depleted Power of Order.
```

```yaml
Character Name: Charles
Chinese Name: 查爾斯
English Name (optional): 
Sex: Unspecified
Titles / Epithets: Captain of the Twelfth Squad (第十二小隊隊長)
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory); captain of the Twelfth Squad in the Recruit Training Camp
Aliases & Forms of Address: 
  - Called "Charles" (查爾斯) by Ron
Relationships: Trained on the same field as Ron for a month; rarely spoke directly with Ron, though Ron holds a favorable impression of Charles and chooses to reinforce the Twelfth Squad first outside Blackstone Outpost.
Speech Style & Personality: Not yet heard speaking directly; holds the squad together under heavy pressure during the Wastelander fight.
```

```yaml
Character Name: Sivara
Chinese Name: 席瓦拉
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Called "Sivara" (席瓦拉) in narration
Relationships: One of the eight apprentices remaining at the end of the Domain of Chaos trial outside Blackstone Outpost; serves as point attacker (主攻手) in the final charge against the four Wastelander elders.
Speech Style & Personality: Decisive and lethal in close quarters; pierces the nearest elder straight through and finishes the last one standing.
```

```yaml
Character Name: First Lord of Sis
Chinese Name: 初代領主
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: First Lord of Sis (初代西斯領主), Great Knight (大騎士)
Sect & Role: Founder and first ruler of Sis Territory (Kingdom of Helius), over two hundred years ago
Aliases & Forms of Address: 
  - Referred to as "the First Lord" (初代領主) or "the First Lord of Sis" (初代西斯領主) by Aunt Mary
Relationships: Predecessor to the current Lord of Sis. Earned a fief for his service and chose the frontier over the kingdom's prosperous heartland, intending to expand eastward into the fallen Kingdom of Gustala using a Wizard Relic.
Speech Style & Personality: Ambitious; reportedly met a grim end from the cost of frequently wielding a Wizard Relic, leaving Sis Territory unable to expand rapidly and temporarily cut off from the kingdom's interior.
```

```yaml
Character Name: Ionel
Chinese Name: 伊奧內爾
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Bishop (主教)
Sect & Role: Bishop (Priest sequence) of the Church of World Salvation (救世教); leader of the oracle expedition to the eastern border of the Kingdom of Helius
Aliases & Forms of Address: 
  - Addressed as "Bishop Ionel" (伊奧內爾主教) or "My Lord Bishop" (主教大人) by Nasar
Relationships: Leads a depleted band (down from nearly a hundred to fewer than ten) alongside knights including Nasar and Athanasi; possesses a past record of invoking Divine Punishment.
Speech Style & Personality: Stern, zealous, and volatile when challenged; eyes emit a faint golden glow when preparing to invoke Divine Punishment. Pragmatic enough to accept Athanasi's mediation and claim the Scepter of the Mind only "for safekeeping."
```

```yaml
Character Name: Nasar
Chinese Name: 納薩爾
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Descendant of the Forsaken (棄絕者後裔)
Sect & Role: Mid-Rank Knight of the Church of World Salvation (救世教)
Aliases & Forms of Address: 
  - Called "Nasar" (納薩爾) by Ionel and Athanasi
Relationships: Subordinate knight in Bishop Ionel's expedition; owner of the ancestral heirloom Scepter of the Mind and secretly carries a relic talisman strong enough to withstand a Great Knight's strike.
Speech Style & Personality: Blunt, grumbling, and impulsive—openly complains about leaving the Empire of Oz for the Morning Star mission—yet immediately turns humble and obedient when threatened with Divine Punishment. Deeply protective of his ancestral scepter.
```

```yaml
Character Name: Athanasi
Chinese Name: 阿塔納西
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain (隊長), Deacon of the Sacred Sword (聖劍執事)
Sect & Role: Respected knight captain of Bishop Ionel's escort knight order in the Church of World Salvation (救世教); temporarily promoted to Deacon of the Sacred Sword after sharing a month of hardship with Bishop Ionel
Aliases & Forms of Address: 
  - Called "Athanasi" (阿塔納西) by Ionel, "Deacon Athanasi" (阿塔納西執事) when invoked formally, and "Captain" (隊長) by Nasar
Relationships: Mediates between Bishop Ionel and Nasar during their standoff over the Scepter of the Mind; tasked by Ionel with supervising Nasar afterward.
Speech Style & Personality: Calm, authoritative, and diplomatic; commands real respect among the expedition's knights, yet strictly defers to Bishop Ionel's church authority.
```

```yaml
Character Name: Fidi
Chinese Name: 菲迪
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: High-Rank Knight (高階騎士)
Sect & Role: High-Rank Knight of the Church of World Salvation (救世教); member of Bishop Ionel's expedition
Aliases & Forms of Address: 
  - Called "Fidi" (菲迪) by Athanasi, Ionel, and Nasar
Relationships: One of the three knights who returned from the failed raid on Sis Territory alongside Athanasi and Nasar.
Speech Style & Personality: Indignant and blunt; directly accuses Nasar of deserting the battle formation and causing the raid to fail.
```

```yaml
Character Name: Jochi
Chinese Name: 喬奇
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Apprentice Instructor (學徒教官)
Sect & Role: Instructor assigned to this year's Knight Apprentices in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Referred to as "Jochi" (喬奇) by his younger brother Narl
Relationships: Narl's older brother; Morris is said to have been lucky to receive Ron as an apprentice.
Speech Style & Personality: Not yet seen directly.
```

```yaml
Character Name: Narl
Chinese Name: 納爾
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Soldier of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Introduces himself as "Narl" (納爾) to Ron
Relationships: Younger brother of Jochi, an apprentice instructor. Meets Ron while helping repair a road west of Town of Sis in Ch. 92.
Speech Style & Personality: Friendly and outspoken; impressed by Ron's strength and eager to have someone to brag about once Ron becomes a Knight.
```

```yaml
Character Name: Fedd
Chinese Name: 費德
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Squad Captain (隊長)
Sect & Role: Quasi-Knight of the Territory Guard (Sis Territory); supervisor of the southwestern road segment during the restoration project
Aliases & Forms of Address: 
  - Addressed as "Captain Fedd" (費德隊長) by Ron
Relationships: Narl's squad captain; welcomes Ron's suggestions for the new Radiant Church and says he will pass them along to the Lord and the residents.
Speech Style & Personality: Warm, encouraging, and eager to gather and relay practical suggestions.
```

```yaml
Character Name: Monte
Chinese Name: 蒙特
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Patrol Captain (巡邏隊隊長)
Sect & Role: Mid-Rank Knight of the Territory Guard (Sis Territory); captain of the patrol squad assigned to Ron
Aliases & Forms of Address: 
  - Addressed as "Captain Monte" (蒙特隊長) by Ron
Relationships: Leads the Formal Knight patrol squad that checks suspicious locations along Ron's route; explains the Church of World Salvation's presence and the territory's assessment of its purpose.
Speech Style & Personality: Vigilant and disciplined; never relaxes while searching for cultists, even after repeated fruitless checks.
```

```yaml
Character Name: Garrick
Chinese Name: 加里克
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of Morris's knight squad (Territory Guard, Sis Territory); Formal Knight
Aliases & Forms of Address: 
  - Called "Garrick" (加里克) by Morris
Relationships: Squadmate under Morris at Gnarlwood Outpost; manages the squad's reserve pouch of Kingdom Gold Coins (205 coins total).
Speech Style & Personality: Dependable and methodical; brings the squad's entire gold coin reserve in anticipation of heavy combat.
```

```yaml
Character Name: Meredi
Chinese Name: 梅瑞迪
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of Morris's knight squad (Territory Guard, Sis Territory); Formal Knight
Aliases & Forms of Address: 
  - Called "Meredi" (梅瑞迪) in narration
Relationships: Quiet squadmate under Morris; earns Morris's full backing for extra *Fire-Kindling Potions* as Meredi prepares to break through the organ limit after the Gnarlwood Forest mission.
Speech Style & Personality: Reserved and speaks up only when it matters; focused on advancing past current physical limits.
```

```yaml
Character Name: Pence
Chinese Name: 彭斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of the Territory Guard (Sis Territory) stationed at Gnarlwood Outpost
Aliases & Forms of Address: 
  - Called "Pence" (彭斯) by Morris
Relationships: Leads the rear support party sent to Gnarlwood Forest to collect Purified Meat after Morris's squad kills the Aberrant Beast; on familiar first-name terms with Morris.
Speech Style & Personality: Has a rough, booming voice and checks on Morris immediately upon arriving.
```

```yaml
Character Name: Lupp
Chinese Name: 盧普
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Called "Lupp" (盧普) by a fellow apprentice
Relationships: Only Knight Apprentice absent from the Clock Tower Square emergency muster in Ch. 75; remains unconscious and sheltered inside the Clock Tower, with his father attending him.
Speech Style & Personality: Not yet seen directly.
```

```yaml
Character Name: Severn
Chinese Name: 塞汶
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Castle Steward (領主管家 / 塞汶管家)
Sect & Role: Steward of Fort Sis (Sis Territory); previously appeared unnamed in Ch. 78
Aliases & Forms of Address: 
  - Addressed as "Steward Severn" (塞汶管家) by Ron
Relationships: Serves the Lord of Sis; manages civilian evacuation logistics inside Fort Sis and delivers the Royal Edict concerning the Lord of Radiance to Ron in Ch. 79.
Speech Style & Personality: Utterly composed and unflappable, with a calm expression and steady gaze even amid chaos.
```

```yaml
Character Name: Dennis
Chinese Name: 丹尼斯
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Knight Apprentice in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Called "Dennis" (丹尼斯) in narration
Relationships: One of the apprentice squad captains/representatives summoned to meet Steward Severn before the main keep in Ch. 80. First to recite the Radiant Maxim aloud and lead the townsfolk in chanting it.
Speech Style & Personality: Eager and impulsive; immediately reads and recites the Royal Edict's maxim without waiting for Ron.
```

```yaml
Character Name: Mata
Chinese Name: 瑪塔
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Soldier of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Called "Mata" (瑪塔) by fellow searchers and Jason
Relationships: Found unconscious beneath rubble with deeply caved-in chest armor during the Ch. 87 aftermath search; rescued by Captain Bulin and evacuated toward Clock Tower Square.
Speech Style & Personality: Unconscious throughout Ch. 87; not yet heard speaking.
```

```yaml
Character Name: Bulin
Chinese Name: 布林
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain (隊長)
Sect & Role: Captain in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Addressed/referred to as "Captain Bulin" (布林隊長) by fellow searchers
Relationships: Wields a black longsword Transcendent Weapon resembling Morris's; slices open Mata's deformed breastplate during the Ch. 87 search, which leaves him nearly collapsed from exhaustion. (Note: In Ch. 251, a squad member named Bulin `布林`—also male via `他`—serves under Captain Eugene and harvests Purified Meat; likely author name reuse.)
Speech Style & Personality: Pragmatic and dutiful; immediately instructs others to carry Mata back carefully and asks for food to recover after wielding his Transcendent Weapon.
```

```yaml
Character Name: Gerard
Chinese Name: 傑拉爾
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Soldier of the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Called "Gerard" (傑拉爾) by Jason
Relationships: Found unconscious beneath a heavy wooden beam during the Ch. 88 aftermath search by Ron using his direct sight of Pollution Patterns; alive though in worse shape than an ordinary mortal.
Speech Style & Personality: Unconscious throughout Ch. 88; not yet heard speaking.
```

```yaml
Character Name: Andre
Chinese Name: 安德烈
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain (隊長)
Sect & Role: Squad captain in the Territory Guard (Sis Territory); Formal Knight
Aliases & Forms of Address: 
  - Addressed as "Captain Andre" (安德烈隊長) by Ron
Relationships: Jason's squad captain. Arrives during the Ch. 89 aftermath search; grateful to Ron for guiding his squad to eight surviving critically wounded soldiers and promises to request territory rewards on Ron's behalf.
Speech Style & Personality: Grateful, direct, and encouraging toward promising juniors.
```

---

```yaml
Character Name: Nina
Chinese Name: 妮娜
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: Mrs. Nina (妮娜夫人)
Sect & Role: Resident of Sis Territory
Aliases & Forms of Address: 
  - Addressed as "Mrs. Nina" (妮娜夫人) by Ron
Relationships: Wife of Instructor Morris and mother of Jenny. Morris's widow.
Speech Style & Personality: Grieving and subdued after Morris's death; no direct speech in Chapter 100.
```

```yaml
Character Name: Jenny
Chinese Name: 珍妮
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: 
Sect & Role: Morris and Nina's young daughter
Aliases & Forms of Address: 
  - Called "Jenny" (珍妮) in narration
Relationships: Daughter of Instructor Morris and Nina.
Speech Style & Personality: Dazed and silent during her father's funeral.
```

```yaml
Character Name: Old George
Chinese Name: 老喬治
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Uncle George (喬治大爺)
Sect & Role: Caretaker of the storeroom at the West Clock Tower Training Ground (Sis Territory)
Aliases & Forms of Address: 
  - Addressed as "Uncle George" (喬治大爺) by Ron
Relationships: Keeps watch over the training equipment and Arnold's box containing the Aberrant Beast horn.
Speech Style & Personality: Relaxed and laconic; warns Ron to stop looking at the Aberrant Beast horn if he feels unwell.
```

```yaml
Character Name: Sandra
Chinese Name: 桑德拉
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: Aunt Sandra (桑德拉阿姨)
Sect & Role: Resident of Town of Sis (Kingdom of Helius)
Aliases & Forms of Address: 
  - Addressed as "Aunt Sandra" (桑德拉阿姨) by Mary
Relationships: A familiar neighbor of Jason and Mary's family.
Speech Style & Personality: Not yet seen directly.
```
```yaml
Character Name: Abe
Chinese Name: 阿貝
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Patrol Squad Member, Deputy Captain (副隊長)
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory); scout and deputy captain
Aliases & Forms of Address: 
  - Called "Abe" (阿貝) by Monte and Ron
Relationships: Patrol squad member who accompanies Monte and Ron into the Garrison Camp in Chapter 111. Serves as the squad's deputy captain and key scout thanks to his extraordinary perception (Ch. 199).
Speech Style & Personality: Casual and boastful about his progress in knight training; dislikes geniuses.
```
```yaml
Character Name: Chris
Chinese Name: 克里斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Quasi-Knight of the Territory Guard (Sis Territory); participant in the Martial Tournament
Aliases & Forms of Address: 
  - Referred to as "Chris" (克里斯)
Relationships: Approaching thirty; fears that backing down from the tournament will extinguish his resolve to advance to Formal Knight.
Speech Style & Personality: Determined and passionate when his chance to advance is at stake.
```
```yaml
Character Name: Adrian
Chinese Name: 阿德里安
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Quasi-Knight of the Territory Guard (Sis Territory); participant in the Martial Tournament
Aliases & Forms of Address: 
  - Referred to as "Adrian" (阿德里安)
Relationships: Chris's longtime acquaintance and opponent in the Martial Tournament; Foss's command helped him create the opening for Chris to advance.
Speech Style & Personality: Ambitious and competitive, but able to offer Chris congratulations after his breakthrough.
```
```yaml
Character Name: Mika
Chinese Name: 米卡
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Knight Apprentice of the Territory Guard (Sis Territory); participant in the Martial Tournament
Aliases & Forms of Address: 
  - Referred to as "Mika" (米卡)
Relationships: Challenged Ron during the Martial Tournament after repeatedly failing to catch him after training.
Speech Style & Personality: Direct and eager to prove himself in a fight.
```

```yaml
Character Name: Jude
Chinese Name: 裘德
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Knight Apprentice of the Territory Guard (Sis Territory); participant in the Martial Tournament
Aliases & Forms of Address: 
  - Referred to as "Jude" (裘德)
Relationships: Participated in the Domain of Chaos trial with Ron; faced him in a Martial Tournament bout.
Speech Style & Personality: Calm and level-headed in combat; accepts defeat with good humor.
```

```yaml
Character Name: Edmund
Chinese Name: 埃德蒙
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Knight Apprentice of the Territory Guard (Sis Territory); participant in the Martial Tournament
Aliases & Forms of Address: 
  - Referred to as "Edmund" (埃德蒙)
Relationships: Participated in the Domain of Chaos trial with Ron; faced him in a Martial Tournament match.
Speech Style & Personality: On good terms with Ron; willing to concede when continuing a fight could affect later matches.
```

```yaml
Character Name: Avrick
Chinese Name: 阿弗裡克
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Quasi-Knight (準騎士)
Sect & Role: Quasi-Knight participant in the Martial Tournament
Aliases & Forms of Address: 
  - Announced as Ron's next opponent after he switched to the Quasi-Knight division.
Relationships: none known.
Speech Style & Personality: Not yet heard speaking.
```
```yaml
Character Name: The Voice in the Shadow
Chinese Name: 陰影中的聲音
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Unidentified presence in the Forsaken ruins
Sect & Role: Unknown; encountered by Bishop Ionel in the ruins
Aliases & Forms of Address: 
  - Referred to as "the voice in the shadow" (陰影中的聲音)
Relationships: In a standoff with Bishop Ionel; knows the Church of World Salvation has little credibility in the Kingdom of Helius.
Speech Style & Personality: Flippant and threatening; pressures Ionel to leave the ruins or become an enemy.
```

```yaml
Character Name: Elfric
Chinese Name: 埃爾弗裡克
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Quasi-Knight of the Territory Guard (Sis Territory); member of Ron's eastern day-shift patrol squad
Aliases & Forms of Address: 
  - Called "Elfric" (埃爾弗裡克) by Ron and squadmates
Relationships: Fellow Quasi-Knight handpicked by Monte to serve in the under-25 eastern day-shift patrol squad alongside Ron and Walter.
Speech Style & Personality: Warm, observant, and quick to offer camaraderie and help when noticing a teammate seems weighed down.
```

```yaml
Character Name: Walter
Chinese Name: 沃爾特
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Quasi-Knight of the Territory Guard (Sis Territory); member of Ron's eastern day-shift patrol squad
Aliases & Forms of Address: 
  - Called "Walter" (沃爾特) in narration
Relationships: Fellow Quasi-Knight handpicked by Monte to serve in the under-25 eastern day-shift patrol squad alongside Ron and Elfric.
Speech Style & Personality: Candid, supportive, and encouraging toward teammates.
```

```yaml
Character Name: Aidan
Chinese Name: 艾丹
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Knight of the Territory Guard (Sis Territory); member of Monte's squad
Aliases & Forms of Address: 
  - Called "Aidan" (艾丹) by Monte
Relationships: Serves under Patrol Captain Monte; rode in the rescue party extracting Ron from the wheat field east of town in Ch. 163 and accompanies the squad into the Domain of Chaos in Ch. 219.
Speech Style & Personality: Briefly speaks in surprise upon spotting light ahead in the Domain of Chaos (Ch. 219).
```

```yaml
Character Name: Osric
Chinese Name: 奧斯里克
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Chief Knight (首席騎士), First Senator (第一元老)
Sect & Role: Head of the Knight Order (Senate) in the Kingdom of Helius; staunch expansionist
Aliases & Forms of Address: 
  - Referred to as "First Senator Osric" (第一元老奧斯里克) in narration
Relationships: Often clashes with the royal family over lords' authority, yet consistently allies with the crown on expanding into the former lands of Gustala.
Speech Style & Personality: Commanding, decisive, and politically astute; rallies the council with formal rhetoric even when outcomes are largely prearranged.
```

```yaml
Character Name: Catherine
Chinese Name: 凱瑟琳
English Name (optional): 
Sex: Female (she/her)
Titles / Epithets: Princess Catherine (凱瑟琳公主), Her Highness Catherine (凱瑟琳殿下)
Sect & Role: Princess of the Kingdom of Helius; King's representative at the Knight Order's monthly public council
Aliases & Forms of Address: 
  - Addressed as "Her Highness Catherine" (凱瑟琳殿下) or "Princess" (公主殿下) by Philip and palace guards
Relationships: Daughter of King Magnus; followed by Benedict; addresses Great Knight Louis as "Uncle Louis". Extended an olive branch to Philip and the Malin Merchant Guild ahead of the eastward expansion.
Speech Style & Personality: Poised and enigmatic; withdraws from the Knight Order council early before the spoils-division debate reaches its climax.
```

```yaml
Character Name: Philip
Chinese Name: 菲利普
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Guildmaster Philip (菲利普會長)
Sect & Role: Guildmaster of the Malin Merchant Guild (麥林商會); middle-aged merchant
Aliases & Forms of Address: 
  - Addressed as "Guildmaster Philip" (菲利普會長) by palace guards and Princess Catherine; referred to as "Philip" (菲利普) in narration
Relationships: Accepted Princess Catherine's olive branch after the Malin Merchant Guild secured a slight head start through its agreement with the Lord of Sis.
Speech Style & Personality: Cautious, pragmatic, and painfully aware of his lower standing before royalty; easily awed by Princess Catherine's radiant presence, yet keeps sharp business instincts when serious terms are laid out.
```

```yaml
Character Name: Benedict
Chinese Name: 貝內迪克特
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Follower of Princess Catherine (Kingdom of Helius)
Aliases & Forms of Address: 
  - Introduces himself as "Benedict" (貝內迪克特) to Guildmaster Philip
Relationships: Serves under Princess Catherine; meets Philip outside the great hall to confirm follow-up details.
Speech Style & Personality: Brief and businesslike.
```

```yaml
Character Name: Magnus
Chinese Name: 馬格努斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: King Magnus (馬格努斯國王), His Majesty (陛下)
Sect & Role: King of the Kingdom of Helius; father of Princess Catherine
Aliases & Forms of Address: 
  - Addressed as "Father" (父親) by Princess Catherine and "His Majesty" (陛下) by palace guards
Relationships: Father of Princess Catherine; feels lingering guilt for steering her into a demanding royal destiny. Protected by Louis, Commander of the Royal Guard.
Speech Style & Personality: Dignified and sharp with state affairs, yet visibly softened and indulgent—sometimes outmaneuvered—around his daughter.
```

```yaml
Character Name: Louis
Chinese Name: 路易
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Great Knight (大騎士), Commander of the Royal Guard (近衛統領)
Sect & Role: Great Knight sworn to the royal family of the Kingdom of Helius; Commander of King Magnus's Royal Guard
Aliases & Forms of Address: 
  - Addressed as "Uncle Louis" (路易叔叔) by Princess Catherine; referred to as "Louis" (路易) in narration
Relationships: Loyal protector of King Magnus since his humble beginnings; tasked by Magnus with escorting Princess Catherine on her eastern inspection tour.
Speech Style & Personality: Not yet seen directly; fiercely loyal, steadfastly keeping the oath sworn before attaining Great Knight rank.
```

```yaml
Character Name: Finn
Chinese Name: 芬恩
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Member of the Malin Merchant Guild (麥林商會); nephew and messenger of Steward Conrad
Aliases & Forms of Address: 
  - Introduces himself as "Finn" (芬恩) to Ron; called "brat" (你這小子) by his uncle Conrad
Relationships: Nephew of Steward Conrad; dispatched to invite Ron to meet Conrad at the East Training Ground in Chapter 188.
Speech Style & Personality: Surprisingly friendly, polite, and deferential to Ron; gets flustered quickly when forgetting etiquette or being teased by his uncle.
```

```yaml
Character Name: Conrad
Chinese Name: 康拉德
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Steward Conrad (康拉德管事)
Sect & Role: Senior steward of the Malin Merchant Guild (麥林商會); trusted confidant of Guildmaster Philip; High-Rank Knight (barely reached the rank via bloodline power; admits he may not match some Mid-Rank Knights in actual combat)
Aliases & Forms of Address: 
  - Referred to as "Steward Conrad" (康拉德管事) by Finn and Ron; addressed as "Uncle" (叔叔) by Finn
Relationships: Uncle of Finn; trusted confidant of Guildmaster Philip who has closed major deals for the guild. Initiates an informal meeting with Ron in Chapter 188 after hearing of his tournament victory over a Quasi-Knight.
Speech Style & Personality: Middle-aged, sharp-eyed, disarmingly informal, and patient; lays out the guild's history and risks candidly to build rapport before turning to recruitment.
```

```yaml
Character Name: Benedic
Chinese Name: 本尼迪克
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Bishop (主教), Bishop Benedic (本尼迪克主教)
Sect & Role: Bishop and priest of the Lord of Radiance (Kingdom of Helius); traveled east to investigate a newly revealed divinely favored soul on the eastern border
Aliases & Forms of Address: 
  - Addressed as "Bishop Benedic" (本尼迪克主教) or "Your Grace" (主教大人) by Conrad and Ron
Relationships: Distinct from Princess Catherine's follower Benedict (`貝內迪克特`). Summoned by Steward Conrad in Chapter 193 to witness Ron's formal partnership contract with the Malin Merchant Guild.
Speech Style & Personality: Middle-aged man in white-and-gold robes with resolute eyes and a stern, uncompromising expression; aloof, terse, and brisk, departing immediately once the contract ceremony concludes.
```

```yaml
Character Name: Igor
Chinese Name: 伊戈爾
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Mid-Rank Knight of the Territory Guard (Sis Territory); primary attacker in Monte's squad
Aliases & Forms of Address: 
  - Called "Igor" (伊戈爾) by Monte and in narration
Relationships: Serves in Monte's squad alongside Abe and Ron as the squad's other primary attacker besides Monte. Stronger than Jason in direct combat.
Speech Style & Personality: Boisterous, rough-edged, and eager for a challenge; relishes the chance to spar with rising prodigies and keeps his fighting spirit high even in defeat.
```

```yaml
Character Name: Kevin
Chinese Name: 凱文
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory) — deceased
Aliases & Forms of Address: 
  - Called "Kevin" (凱文) by Monte and in narration
Relationships: Served in Monte's squad during the expedition into the Domain of Chaos inside the Dreaming Forest. Killed by the Wastelander warrior's greataxe in Chapter 221.
Speech Style & Personality: Not heard speaking directly; cleaved in two before reacting to the berserk Wastelander warrior's reckless strike.
```

```yaml
Character Name: Dadanai
Chinese Name: 達達奈
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Wastelander Warrior guarding the altar inside the Dreaming Forest's Domain of Chaos
Aliases & Forms of Address: 
  - Called "Dadanai" (達達奈) in narration
Relationships: Surviving Wastelander Warrior who stood by as his comrade was killed in Ch. 223; receives the Wastelander Elder's Smoke Armor in Ch. 224.
Speech Style & Personality: Blunt, scornful, and battle-savvy. Dislikes relying on comrades, yet understands human Battle Formations well enough to ignore flankers and hunt the commander directly.
```

```yaml
Character Name: Bran
Chinese Name: 布蘭
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory) — deceased
Aliases & Forms of Address: 
  - Called "Bran" (布蘭) by Monte and in narration
Relationships: Served in Monte's squad during the expedition into the Domain of Chaos inside the Dreaming Forest. Killed by the Wastelander Warrior Dadanai in Chapter 227 while Ron was circling behind the altar.
Speech Style & Personality: Not heard speaking directly; died suddenly without awareness or pain.
```

```yaml
Character Name: Kanar
Chinese Name: 迦納爾
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Wastelander Warrior guarding the altar inside the Dreaming Forest's Domain of Chaos — deceased
Aliases & Forms of Address: 
  - Called "Kanar" (迦納爾) in narration (Ch. 228)
Relationships: Fellow Wastelander Warrior alongside Dadanai; killed by Monte's squad in Chapter 223, after which his corpse was drained by the Wastelander Elder to forge Smoke Armor.
Speech Style & Personality: Not named until after death in Chapter 228; Dadanai recalls his death cautiously during combat.
```

```yaml
Character Name: Gianhamonos
Chinese Name: 吉安哈摩諾斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Wastelander Elder (荒民長老)
Sect & Role: Wastelander Elder overseeing blood-seeping altar rituals inside the Dreaming Forest's Domain of Chaos — deceased
Aliases & Forms of Address: 
  - Called out as "Gianhamonos" (吉安哈摩諾斯) by Dadanai (Ch. 229)
Relationships: Elder presiding over the altar guarded by Dadanai and Kanar; forged Smoke Armor from Kanar's corpse (Ch. 224) and maintains the speed-dampening protective domain around the altar. Slain by Ron in Chapter 230.
Speech Style & Personality: Not yet heard speaking directly; relies on his speed-dampening protective domain, which slows movement, sound, and air indiscriminately.
```

```yaml
Character Name: Bing Dwen Dwen
Chinese Name: 冰墩墩
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Extreme-cold transcendent creature contracted to Ron (symbiotic bond)
Aliases & Forms of Address: 
  - Named "Bing Dwen Dwen" (冰墩墩) by Ron after the 2022 Beijing Winter Olympics panda mascot (Ch. 237)
Relationships: Bound to Ron via a Symbiotic Mark; assists Ron's Bloodline Awakening and cultivation of *Frost Body Protection* overnight in exchange for Life Energy.
Speech Style & Personality: Resembles a fluffy flying guinea pig outside its extreme-cold state; playful, squeaky, and fond of whistling and tumbling across Ron's palm for extra Life Energy.
```

```yaml
Character Name: Gal
Chinese Name: 加爾
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory)
Aliases & Forms of Address: 
  - Introduced as "Gal" (加爾) by Monte (Ch. 237)
Relationships: Newly assigned replacement in Monte's squad alongside Ned following the squad's casualties in the Dreaming Forest. Senior to Ron in years of service.
Speech Style & Personality: Polite and noticeably deferential upon learning Ron already advanced and joined Monte's squad ahead of them (Ch. 238).
```

```yaml
Character Name: Ned
Chinese Name: 耐德
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory) — deceased
Aliases & Forms of Address: 
  - Introduced as "Ned" (耐德) by Monte (Ch. 237)
Relationships: Newly assigned replacement in Monte's squad alongside Gal following the squad's casualties in the Dreaming Forest. Senior to Ron in years of service. Killed in the aftermath of the collision with the White Wolf Metamorphosed Beast, stopping breathing alongside Huck before reaching camp (Ch. 266).
Speech Style & Personality: Polite and noticeably deferential upon learning Ron already advanced and joined Monte's squad ahead of them (Ch. 238).
```

```yaml
Character Name: Elder Tam
Chinese Name: 塔姆長老
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Wastelander Elder (荒民長老)
Sect & Role: Wastelander Elder collaborating uneasily with Bishop Ionel at the ruined hall south of Gnarlwood Forest
Aliases & Forms of Address: 
  - Addressed as "Elder Tam" (塔姆長老) by Bishop Ionel (Ch. 238)
Relationships: Leads seven or eight Wastelanders (alongside another unnamed elder) tasked with shaping a Divine Domain for Bishop Ionel. Wields an iron staff hung with an infant's skull.
Speech Style & Personality: Volatile, blustering, and quick to demand compensation when his tribesmen are killed; noticeably curbs his arrogance upon seeing Ionel's two giant wolves.
```

```yaml
Character Name: Eugene
Chinese Name: 尤金
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain (隊長)
Sect & Role: Squad captain in the Territory Guard (Sis Territory); leads Eugene's squad (`尤金小隊`)
Aliases & Forms of Address: 
  - Called "Eugene" (尤金) by Monte (Ch. 246)
Relationships: Takes over night-watch duty from dusk until the early hours at the Third Column's temporary camp in the Ruins Forest when Monte's squad rotates off patrol (Ch. 246). Fights alongside Monte's squad during the night raid in Ch. 248 (sex confirmed as Male via `他`).
Speech Style & Personality: Pragmatic and vigilant; would rather face two Aberrant Beasts head-on than let an unseen enemy profit from the shadows (Ch. 248).
```

```yaml
Character Name: Bater
Chinese Name: 巴特爾
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Territory Guard soldier/knight assigned to Sector Four (Sis Territory)
Aliases & Forms of Address: 
  - Called out as "Bater" (巴特爾) by Monte and Igor (Ch. 251)
Relationships: Familiar comrade of Monte and Igor serving in one of Sector Four's two clearing squads during the Gnarlwood Forest / Ruins Forest operation (Ch. 251).
Speech Style & Personality: Not yet individually distinguished in dialogue (one of Bater or Agula playfully demands Monte treat them to Goldhazel Liquor from the Malin Merchant Guild after the mission).
```

```yaml
Character Name: Agula
Chinese Name: 阿古拉
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Territory Guard soldier/knight assigned to Sector Four (Sis Territory)
Aliases & Forms of Address: 
  - Called out as "Agula" (阿古拉) by Monte and Igor (Ch. 251)
Relationships: Familiar comrade of Monte and Igor serving in one of Sector Four's two clearing squads during the Gnarlwood Forest / Ruins Forest operation (Ch. 251).
Speech Style & Personality: Not yet individually distinguished in dialogue (one of Bater or Agula playfully demands Monte treat them to Goldhazel Liquor from the Malin Merchant Guild after the mission).
```

```yaml
Character Name: Sven
Chinese Name: 斯汶
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Knight Sven (斯汶騎士)
Sect & Role: Mid-Rank Knight of the Malin Merchant Guild's escort guard; leader of the six-knight relief squad dispatched to back up Sis Territory (Ch. 254)
Aliases & Forms of Address: 
  - Introduces himself as "Sven" (斯汶) to the Sis Territory knights; addressed as "Knight Sven" (斯汶騎士) by Monte and Ron
Relationships: Dispatched by the Malin Merchant Guild to assist Sis Territory and ordered privately by Steward Conrad to watch over Ron's safety and escort him back if an enemy proves unstoppable.
Speech Style & Personality: Pragmatic, free of arrogance, and quietly deferential toward Ron; admits his own talent won't carry him to High-Rank Knight alone and hopes to build ties with the boy Conrad values so highly.
```

```yaml
Character Name: Zain
Chinese Name: 扎因
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: Veteran soldier/knight of the Territory Guard (Sis Territory) stationed at the Ruins Forest forward camp (Ch. 257)
Aliases & Forms of Address: 
  - Introduces himself as "Zain" (扎因) to Ron; addressed as "Uncle" (大叔) by Ron
Relationships: Friend of Jason (`傑森`); recognizes Ron immediately from Jason's stories about his "son-in-law-to-be" (`準女婿`).
Speech Style & Personality: Warm, cheerful, and approachable; happily shares camp supply rules with Ron before redeeming his own *Fire-Kindling Potion*.
```

```yaml
Character Name: Huck
Chinese Name: 哈克
English Name (optional): 
Sex: Unspecified
Titles / Epithets: 
Sect & Role: Member of Monte's squad in the Territory Guard (Sis Territory) — deceased
Aliases & Forms of Address: 
  - Referred to as "Huck" (哈克) in narration (Ch. 266)
Relationships: Member of Monte's squad; killed in the aftermath of the collision with the White Wolf Metamorphosed Beast, stopping breathing alongside Ned before reaching camp (Ch. 266).
Speech Style & Personality: Not heard speaking directly.
```

```yaml
Character Name: Oleg
Chinese Name: 奧列格
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Priest Oleg (奧列格祭司)
Sect & Role: Priest of the Lord of Radiance in Sis Territory's church; one of the new priests who awakened to the power of the Holy Light on his own (slightly after Theodore)
Aliases & Forms of Address: 
  - Addressed as "Priest Oleg" (奧列格祭司) by Ron and wounded knights
Relationships: At odds with Bishop Theodore (`不對付`), yet unwilling to let wounded comrades die over pride or authority. Demonstrates a more efficient, concentrated Holy Light healing technique (five finger-length shafts of condensed light) than Theodore's broad enveloping glow (Ch. 267).
Speech Style & Personality: Proud, prickly, and competitive toward Theodore, yet principled enough to prioritize the critically wounded when pressed.
```

```yaml
Character Name: Theodore
Chinese Name: 西奧多
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Bishop Theodore (西奧多主教), Apostle of the Holy Light (聖光使徒)
Sect & Role: Bishop of the Radiant Church in Sis Territory; pioneer who awakened to the power of the Holy Light on his own and trained the territory's new priests
Aliases & Forms of Address: 
  - Addressed as "Theodore" (西奧多), "Bishop Theodore" (西奧多主教), or "Your Grace" (主教大人) by Ron
Relationships: At odds with Priest Oleg (`不對付`). Views Ron as uniquely suited to grasp the essence of the Holy Light and offers him Holy Light Enlightenment (Ch. 158–159, 267–268).
Speech Style & Personality: Calm, measured, and serene in bearing; sharply dismissive of Oleg's methods yet genuinely eager to guide Ron onto the path of the Holy Light.
```

```yaml
Character Name: Owen
Chinese Name: 歐文
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Captain (隊長)
Sect & Role: Captain of the Quasi-Knight squad accompanying Knight Ron in the Ruins Forest (Territory Guard, Sis Territory)
Aliases & Forms of Address: 
  - Called "Owen" (歐文) by Ron (Ch. 279)
Relationships: Commands the Quasi-Knight squad paired with Ron in the Ruins Forest mist across Ch. 275–278; previously appeared unnamed as the squad captain (speaking in Ch. 275–276).
Speech Style & Personality: Disciplined, dutiful, and possesses solid basic appraisal skills; obeys Ron's field orders promptly even when puzzled by their purpose.
```

```yaml
Character Name: Dragan
Chinese Name: 德拉甘
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Lord Dragan (德拉甘大人)
Sect & Role: High-Rank Knight of the Malin Merchant Guild (麥林商會); senior guild commander inside the southern temporary camp in the Ruins Forest (Ch. 284)
Aliases & Forms of Address: 
  - Addressed as "Lord Dragan" (德拉甘大人) by Sven
Relationships: Supervises Sven and takes Ron directly under the Malin Merchant Guild's command, negotiating with Waynes inside the central command tent.
Speech Style & Personality: Composed, commanding, and protective of his guild's own; polite in form yet blunt and uncompromising when asserting authority over Waynes.
```

```yaml
Character Name: Lucas
Chinese Name: 盧卡斯
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Priest Lucas (盧卡斯祭司)
Sect & Role: Priest of the Lord of Radiance serving with Sis Territory's main force in the Ruins Forest (Ch. 284)
Aliases & Forms of Address: 
  - Addressed as "Priest Lucas" (盧卡斯祭司) by Ron and Sven
Relationships: Sole surviving priest with the main force after the other priest was killed by Aberrant Beasts when the mist first rose; acquainted with Ron from Town of Sis's communal chanting rituals.
Speech Style & Personality: Calm, unhurried, and willing to share practical healing observation with Ron while tending critically wounded soldiers.
```

```yaml
Character Name: Otto
Chinese Name: 奧托 / 奧拓
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: High-Rank Knight of the Malin Merchant Guild (麥林商會); one of the three separated guild High-Rank Knights retrieved by Dragan in the Ruins Forest (Ch. 300)
Aliases & Forms of Address: 
  - Called "Otto" (奧托 / 奧拓) by Dragan and in narration (raw Ch. 300 introduces him as `奧托` once and uses `奧拓` thereafter; harmonized to *Otto*)
Relationships: Comrade of Dragan; ambushed by two Metamorphosed Beasts and carried back to the southern camp critically wounded with a severed windpipe/artery and hollowed abdomen.
Speech Style & Personality: Unable to speak due to a severed windpipe; remains conscious through sheer High-Rank Knight vitality and gestures calmly for Ron to treat him freely.
```

```yaml
Character Name: Seti
Chinese Name: 塞提
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: 
Sect & Role: High-Rank Knight of the Malin Merchant Guild (麥林商會); guild High-Rank Knight stationed inside the central tent of the Ruins Forest southern camp alongside Waynes (Ch. 316)
Aliases & Forms of Address: 
  - Addressed as "Knight Seti" (塞提騎士) by Ron; referred to as "Seti" (塞提) in narration
Relationships: Serves in the Malin Merchant Guild alongside Dragan and Sven; previously remained unnamed inside the central command tent (Ch. 308, 314–315). Holds high hopes for the power of the Holy Light and watches Ron closely after picking up layers of hidden intent in his visit.
Speech Style & Personality: Composed, observant, and pragmatic, with a touch of aloof reserve. Uses High-Rank Knight instinctive perception to gauge emotional states and tests visitors with seemingly reassuring remarks.
```

## 2. Locations & Factions (地點與勢力)

```yaml
Location Name: Sis Territory Public Cemetery
Location Chinese Name: 西斯領墓園
Location English Name (optional): 
Type: Public Cemetery / Landmark
Notes: Public burial ground outside Fort Sis, built against the mountain. Ordinary residents of Sis Territory are buried here; the Lord's family has a separate family burial ground.
```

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
Notes: The main settlement of Sis Territory. Protected by Evil-Warding Runes adorning wooden dwellings, patrol soldiers, and strict Dusk/Dawn curfew bells.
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

```yaml
Location Name: Territory Guard
Location Chinese Name: 領地衛隊
Location English Name (optional): 
Type: Armed Force / Faction
Notes: Armed defensive force of Sis Territory wielding transcendent power; fields a little over two hundred Formal Knights (Ch. 83). Protects the settlement against Evil Spirits and the annual midsummer Aberrant Beast Invasion.
```

```yaml
Location Name: West Clock Tower Training Ground
Location Chinese Name: 鐘樓西訓練場
Location English Name (optional): 
Type: Training Facility / Landmark
Notes: Training ground west of the Central Clock Tower in Town of Sis where Territory Guard recruitment takes place.
```

```yaml
Location Name: East Training Ground
Location Chinese Name: 鎮東訓練場
Location English Name (optional): 
Type: Training Facility / Landmark
Notes: Training ground in the eastern part of Town of Sis; starting point and destination of Ron's patrol route.
```

```yaml
Location Name: Southeast Garrison
Location Chinese Name: 東南衛所
Location English Name (optional): 
Type: Territory Guard Garrison / Landmark
Notes: Garrison in the southeastern part of Town of Sis, reached on Ron's patrol route.
```

```yaml
Location Name: Southwest Garrison
Location Chinese Name: 西南衛所
Location English Name (optional): 
Type: Territory Guard Garrison / Landmark
Notes: Garrison in the southwestern part of Town of Sis, reached on Ron's patrol route.
```

```yaml
Location Name: Lord's Castle
Location Chinese Name: 領主城堡
Location English Name (optional): 
Type: Landmark / Fortress
Notes: Castle situated along the north edge of Town of Sis's main market square alongside the Central Clock Tower. Also known as Fort Sis (西斯堡).
```

```yaml
Location Name: Fort Sis
Location Chinese Name: 西斯堡
Location English Name (optional): 
Type: Fortress / Landmark
Notes: Name of the Lord's Castle north of the Central Clock Tower. Built against a mountain on a low hill encircled by a long river flowing from northwest to northeast; the Central Clock Tower is also enclosed on the mountainside castle's bank by this river.
```

```yaml
Location Name: Clock Tower Square
Location Chinese Name: 鐘樓廣場
Location English Name (optional): 
Type: Landmark / Public Square
Notes: Main square surrounding the Central Clock Tower in Town of Sis, crossed during Territory Guard apprentice recruitment runs.
```

```yaml
Location Name: Inheritance Chamber
Location Chinese Name: 傳承室
Location English Name (optional): 
Type: Landmark / Secret Facility
Notes: Natural stone cavern beneath the main keep of Fort Sis (also called 地下傳承室 / underground Inheritance Chamber), housing a plain circular pool filled with blue-dyed water and a nearly meter-tall miniature blue iceberg that emits bone-piercing cold. Used to pass down the *Frost Breathing Method* to incoming Knight Apprentices.
```

```yaml
Location Name: Royal Capital
Location Chinese Name: 王都
Location English Name (optional): 
Type: City / Landmark
Notes: Capital of the Kingdom of Helius; hosts a Midsummer Festival auction where Sun Holy Water is slated to go up for bidding at a starting price of 5,000 Kingdom Gold Coins.
```

```yaml
Location Name: Merchant Guild
Location Chinese Name: 商會
Location English Name (optional): 
Type: Organization / Guild
Notes: Merchant guilds mandated by the Kingdom of Helius to visit remote frontier territories like Sis Territory once a year, trading necessities such as salt and arms and exchanging warped Kingdom Gold Coins at a loss.
```

```yaml
Location Name: Bloodfire Squad
Location Chinese Name: 血火小隊
Location English Name (optional): 
Type: Military Squad / Faction
Notes: Five-man Knight Apprentice squad (future Knight Squad) in the Territory Guard formed by Kale, Justin, Dimi, Pat, and Ron. Named for hatred toward Aberrant Beasts as deep as blood and friendship between comrades as fierce as fire.
```

```yaml
Location Name: Blackstone Outpost
Location Chinese Name: 黑石崗哨
Location English Name (optional): 
Type: Outpost / Landmark
Notes: Territory Guard perimeter outpost located in the southwest corner of Sis Territory, less than 500 meters beyond the borders. Built of black stone from a nearby quarry (which also supplies the territory's paving flagstones) with a timber roof and a surrounding palisade of trimmed living trees woven with vines; destination of the Knight Apprentices' first field training march.
```

```yaml
Location Name: Ninth Squad
Location Chinese Name: 第九小隊
Location English Name (optional): 
Type: Military Squad / Faction
Notes: Apprentice squad of the Recruit Training Camp (新兵訓練營) in Sis Territory's Territory Guard, led by Laurie. One of the six squads (30 recruits total) to reach Blackstone Outpost.
```

```yaml
Location Name: Seventh Squad
Location Chinese Name: 第七小隊
Location English Name (optional): 
Type: Military Squad / Faction
Notes: Temporarily assembled Knight Apprentice squad fighting outside Blackstone Outpost alongside the Bloodfire Squad and Ninth Squad.
```

```yaml
Location Name: Malin Merchant Guild
Location Chinese Name: 麥林商會
Location English Name (optional): 
Type: Organization / Guild
Notes: Merchant guild originally headquartered in what is now the Kingdom of Crete; relocated to the Kingdom of Helius over a century ago during Crete's independence from the Angmar Commercial Alliance. Built immense prestige by reliably taking on kingdom-backed, unprofitable duties (including repeat runs to Sis Territory), and its Guildmaster at the time was ennobled roughly ten years ago. Its steward previously attempted to recruit Brandon and Morris away from Sis Territory.
```

```yaml
Location Name: Twelfth Squad
Location Chinese Name: 第十二小隊
Location English Name (optional): 
Type: Military Squad / Faction
Notes: Apprentice squad of the Recruit Training Camp (新兵訓練營) in Sis Territory's Territory Guard, led by Charles. First squad reinforced by Ron and the Bloodfire Squad outside Blackstone Outpost.
```

```yaml
Location Name: Kingdom of Gustala
Location Chinese Name: 古斯塔拉王國
Location English Name (optional): 
Type: Fallen Kingdom / Realm
Notes: Powerful kingdom that ruled the eastern wilderness and the region now occupied by Sis Territory before falling long ago. Over two hundred years ago, the First Lord of Sis aimed to reclaim its former lands using a Wizard Relic. (Author name drift: written `古斯塔拉` in Ch. 57, slipped as `古斯塔夫` in Ch. 63, and transposed to `古拉塔斯` from Ch. 98 onward—Ch. 98, 100, 126, 127, 166, 169+; always harmonize to *Gustala*.)
```

```yaml
Location Name: Empire of Oz
Location Chinese Name: 奧茲帝國
Location English Name (optional): 
Type: Empire / Realm
Notes: Distant empire northwest of the Kingdom of Helius (continent's strongest nation, with Helius second) where Bishop Ionel and Nasar enjoyed comfortable positions before setting out on the Church of World Salvation's Morning Star mission to the eastern border of the Kingdom of Helius.
```

```yaml
Location Name: Church of World Salvation
Location Chinese Name: 救世教
Location English Name (optional): 
Type: Religious Organization / Cult
Notes: Religious faction (also called `救世教會` and `救世會` in Ch. 71/84) worshipping the God of Redemption, divided into two internal orders/sequences—Priests (`祭司`) and Knights (`騎士`). Absolute mortal enemy of the Kingdom of Helius (no compromise; executed on sight). Maintains footholds across multiple nations, enabling Ionel's expedition to travel over five thousand kilometers to Sis Territory's southern frontier. Its strict doctrine (`必彰顯救贖正道`) forbids members from disguising their identities. By Ch. 60, Ionel's remaining expedition consists of himself plus seven knights (two High-Rank Knights and five Mid-Rank Knights).
```

```yaml
Location Name: Land of Divine Punishment
Location Chinese Name: 神罰之地
Location English Name (optional): 
Type: Region / Landmark
Notes: Forbidden or cursed expanse lying immediately east of Sis Territory and the Kingdom of Helius, marking the eastern edge of the nations.
```

```yaml
Location Name: Ruins of the Forsaken
Location Chinese Name: 棄絕者遺蹟
Location English Name (optional): 
Type: Ruins / Landmark
Notes: Brambled ruins situated near Sis Territory's southern border where dormant Aberrant Beasts shelter. Used by Bishop Ionel to rouse and drive Aberrant Beasts northward via the Scepter of the Mind.
```

```yaml
Location Name: Gnarlwood Outpost
Location Chinese Name: 虯木崗哨
Location English Name (optional): 
Type: Outpost / Landmark
Notes: Territory Guard outpost south of Sis Territory bordering Gnarlwood Forest (虯木森林); features a watchtower (虯木哨塔) and serves as the forward staging point and first defensive line against the Aberrant Beast and cultist incursion.
```

```yaml
Location Name: Holy Spirit Cult
Location Chinese Name: 聖靈教
Location English Name (optional): 
Type: Religious Organization / Cult
Notes: Infamous cult suspected by Morris of orchestrating four or five large-scale sacrifices along the eastern border during the year.
```

```yaml
Location Name: Order of Supreme Virtue
Location Chinese Name: 至善騎士團
Location English Name (optional): 
Type: Religious Organization / Cult
Notes: Cultist knightly order mentioned alongside the Holy Spirit Cult by one of Morris's squadmates when hearing cultists were sighted south of Sis Territory.
```

```yaml
Location Name: Radiant Church
Location Chinese Name: 光輝教堂
Location English Name (optional): 
Type: Church / Landmark
Notes: Church planned for the eastern part of Town of Sis at the residents' request, for communal recitation of the Radiant Maxim (Ch. 96).
```

---

```yaml
Location Name: Garrison Camp
Location Chinese Name: 戍衛營地
Location English Name (optional): 
Type: Territory Guard Garrison / Knight Training Camp
Notes: Large camp where the Territory Guard's Formal Knights are stationed and train; reached by heading north from the western road (Ch. 111).
```

```yaml
Location Name: Transcendent Creature Breeding Chamber
Location Chinese Name: 超凡生物培育室
Location English Name (optional): 
Type: Facility / Landmark
Notes: The mostly intact central hall within the Ruins of the Forsaken, containing twelve stone platforms and surviving facilities used to breed Transcendent creatures; Ionel has bred one successful specimen here.
```

```yaml
Location Name: Knight Order
Location Chinese Name: 騎士團
Location English Name (optional): 
Type: Organization / Political Body / Faction
Notes: Headquartered in the Royal Capital of Helius; also functions as the kingdom's Senate (`元老院` / `元老會`). Great Knights enter automatically as Senators; High-Rank Knights may join with a Senator's nomination and majority approval. Holds power nearly rivaling the throne and must approve nationwide decrees such as Royal Edicts.
```

```yaml
Location Name: Gustala Swordsmanship Research Society
Location Chinese Name: 古拉塔斯劍術研究會
Location English Name (optional): 
Type: Faction / Organization
Notes: Founded by early upper-class exiles from the fallen Kingdom of Gustala in the Kingdom of Helius; preserves Gustala transcendent inheritances. Expanded from forging tied to swordsmanship across multiple industries, controlling nearly 30% of Helius's transcendent weapon output at its peak. Staunch supporter of the royal eastern expansion plan. (Author uses `古拉塔斯`; harmonized to *Gustala*.)
```

```yaml
Location Name: Gustala Remnant Mutual Aid Society
Location Chinese Name: 古拉塔斯遺民互助會
Location English Name (optional): 
Type: Faction / Organization
Notes: Started as a grassroots mutual aid group helping newly arrived Gustala exiles settle in the Kingdom of Helius. After receiving backing from the Gustala Swordsmanship Research Society, it expanded rapidly into a brotherhood-like, semi-underworld organization operating openly under its original name. Staunch supporter of the royal eastern expansion plan. (Author uses `古拉塔斯`; harmonized to *Gustala*.)
```

```yaml
Location Name: Kingdom of Crete
Location Chinese Name: 克里特王國
Location English Name (optional): 
Type: Kingdom / Realm
Notes: Kingdom located north of the Kingdom of Helius. Its current territory formerly belonged to the Angmar Commercial Alliance; achieved independence after more than a decade of protracted negotiations. Original home of the Malin Merchant Guild's headquarters.
```

```yaml
Location Name: Angmar Commercial Alliance
Location Chinese Name: 安格瑪商業聯盟
Location English Name (optional): 
Type: Commercial Alliance / Faction
Notes: Former holder of the territory now occupied by the Kingdom of Crete. Sold or ceded that land to the Cretan royal family during Crete's independence, prompting the Malin Merchant Guild to relocate to the Kingdom of Helius.
```

```yaml
Location Name: Crimson Mist Hills
Location Chinese Name: 紅霞丘陵
Location English Name (optional): 
Type: Region / Landmark
Notes: Hilly terrain east of Sis Territory. Relatively safe outside clear mornings, but at dawn on sunny days rising mist scatters a dreamlike crimson glow across the sky—lethal miasma formed by a Source of Chaos merging with ancient local vapors (Ch. 214).
```

```yaml
Location Name: Dreaming Forest
Location Chinese Name: 迷夢森林
Location English Name (optional): 
Type: Forest / Hazardous Region
Notes: Dangerous forest lying south of the Crimson Mist Hills (southeast of Sis Territory), capable of luring travelers deep inside at any hour until they vanish without a trace. Suspected of harboring a Domain of Chaos or an unusual Source of Chaos at its core; Sis Territory rings its perimeter with Beacons to monitor it and slow its expansion via the Power of Order (Ch. 214).
```

```yaml
Location Name: Evil Spirit Mine
Location Chinese Name: 邪靈礦坑
Location English Name (optional): 
Type: Mine / Hazardous Region
Notes: Charted hazardous zone northwest of Sis Territory constantly haunted by Evil Spirits. None of the Evil Spirits there possess intelligence, so they dare not approach Sis Territory—otherwise it might pose the greatest threat of all surrounding hazardous zones (Ch. 215).
```

```yaml
Location Name: Ruins Forest
Location Chinese Name: 遺蹟森林
Location English Name (optional): 
Type: Forest / Hazardous Region
Notes: Ordinary woodland lying between the southern edge of Gnarlwood Forest and the wizard ruins. Unlike Gnarlwood Forest's gnarled, net-woven branches, it poses little physical obstacle to knights or ordinary travelers, making ambush possible from any direction. Sis Territory establishes a temporary forward camp at its northern edge (Ch. 241).
```

```yaml
Location Name: Brotherhood of the Holy Light
Location Chinese Name: 聖光兄弟會
Location English Name (optional): 
Type: Organization / Faction
Notes: Secret fellowship founded by Ron and Theodore in Ch. 273, initially operating under the cover of the Church of the Lord of Radiance. Composed of Apostles of the Holy Light (bonded directly with the world) and bestowed Holy Light Priests, united to save the world; everyone speaks equally in discussion, while decision-making weight scales with quantified Holy Light permissions.
```

```yaml
Location Name: Middle-earth
Location Chinese Name: 中土世界
Location English Name (optional): 
Type: World / Continent
Notes: Ron's provisional name for the nameless world (and its sole civilized landmass, the Continent of Middle-earth / 中土大陸) where the Kingdom of Helius sits, revealed during his post-surge Holy Light insight in Ch. 282.
```

```yaml
Location Name: Garrison Squad 36
Location Chinese Name: 戍衛36隊
Location English Name (optional): 
Type: Military Squad / Faction
Notes: Territory Guard garrison unit designation called out by Owen and his squad when breaking into the southern temporary camp inside the Ruins Forest in Ch. 283.
```

## 3. Magic System, Runes & Worldbuilding Terms (超凡體系與專有名詞)

### Core Concepts & Paths

| Chinese Term | English Rendering | Notes / Usage |
| :--- | :--- | :--- |
| 巫師世界 | Wizarding World | Setting; three thousand years after a civilization-ending Great Cataclysm (大劫). |
| 舊法 | the Old Ways / Old Law | Ancient, severed wizarding/transcendent paths lost after the Great Cataclysm. |
| 新法 | the New Ways / New Law | Newly forged transcendent paths built by dissecting runes, laws, and pollution. |
| 超凡之路 | Path of Transcendence | General term for supernatural advancement beyond mortal limits. |
| 比武大會 | Martial Tournament | Public combat tournament announced by the Lord of Sis (Ch. 106). |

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
| 退邪符文 | Evil-Warding Runes | Protective runes adorning wooden houses in Town of Sis to repel supernatural threats. |
| 雜質 | Impurities | Stray foreign rune patterns from outside pollution tangled into the Ron Patterns on Ron's sphere. |
| 落幕鐘聲 | Dusk Curfew Bell | Evening bell from the Central Clock Tower signaling mandatory curfew indoors. |
| 晨鐘 | Dawn Bell | Morning bell signaling the end of nighttime curfew. |
| 世界汙染 | World Pollution | Ron's hypothesis for ambient supernatural contamination directed at all things in the Wizarding World. |
| 法則資訊 | Law Information | Ron's alternate hypothesis that the Mysterious Rune Patterns represent world-law data targeting him specifically. |
| 王國祝福 | Kingdom's Blessing | A protective blessing purportedly held by territories of the Kingdom of Helius to repel Evil Spirits. |
| 超凡之力 | Transcendent Power | Supernatural power wielded by knights and members of the Territory Guard. |
| 騎士 | Knight | Warriors wielding transcendent power; even they cannot guarantee surviving a night outside protected lands. |
| 畸變獸 | Aberrant Beast | Monstrous mutated creatures posing an annual midsummer threat to Sis Territory. |
| 畸變獸入侵 | Aberrant Beast Invasion | Annual midsummer onslaught against Sis Territory; the original Ron's father died in the invasion five years prior. |
| 鞭刑 | Flogging | Most common corporal punishment under Sis Territory law (12 lashes per party for brawling, doubled to 24 at night). |
| 完全代入模式 | Full Immersion Mode | State in which Ron fully engages his light-sphere soul to directly pilot and control his host body. |
| 待機狀態 | Standby Mode | Ron's term for the idle rest state of his Pure White Sphere of Light when disengaged from Full Immersion Mode. |
| 超凡者 | Transcendent | Individuals who wield transcendent power, such as Knights and members of the Territory Guard. |
| 載體 | Vessel | Ron's term for the native 'Ron's' physical body acting as a container and shelter for his light-sphere soul. |
| 綜合煉體術 | Comprehensive Body-Refining Art | Suite of effective exercise Programs Ron compiled by tracking rune pattern shifts on his light sphere; can be executed as a full suite or as individual body-part modules. |
| 程式 | Program | Ron's preferred term (reflecting his pre-transmigration job as a programmer) for a specific set of Mysterious Rune Pattern changes that can execute automatically in the background. |
| 超凡因子 | Transcendent Factor | Ubiquitous mysterious element discovered by Ron (abundant in Leah's wondrous beef and present in trace amounts in 'Ron's' body) that triggers drifting rune patterns on his light sphere. |
| 高階騎士 | High-Rank Knight | Upper knightly rank; Sis Territory has only one (the Lord of Sis). Within their own sensory range, a High-Rank Knight can see through everything—including whether someone has already advanced (Ch. 191)—via passive integration of ordinary senses plus extrasensory perception (Ch. 192). |
| 超感能力 | Extrasensory Perception | High-Rank Knight sensory layer exceeding normal bodily senses (e.g., faintly sensing writing inside a closed document). Can be shielded by a Knight's protective intent/will, unlike physical cues such as heartbeat, footsteps, or scent (Ch. 192). |
| 正式騎士 | Formal Knight | Full-fledged knight who has condensed a Life Seed; Territory Guard members are not sent outside the territory to fight before reaching this rank. |
| 生命種子 | Life Seed | Core condensed to advance into a Formal Knight. |
| 生命能量 | Life Energy | Vital transcendent energy whose circulation signals exceptional talent and can be applied practically (such as instantly drying a damp bench). Jason later describes it as a hypothetical energy rather than a real physical one—more like a manifestation of transcendent power circulating inside a knight's body. |
| 智慧輔助系統 | Intelligent Assistance System | Ron's analogy for the Life Seed: an instinct-based system that automatically coordinates Life Energy and bodily force, while remaining under the Knight's conscious control and entrusting operations to the subconscious. |
| 準生命能量 | Quasi-Life Energy | A virtual, quantifiable state created by the reaction between the Transcendent Factor and the body; when the body has sufficient nutrients, it can quickly convert into Life Energy. |
| 火牛肉 | Fire Beef | Special beef rich in the Transcendent Factor (the wondrous roasted beef Leah gave Ron); consumed by knights and Territory Guard recruits to build strength and cultivate Life Energy. |
| 騎士種子 | Knight Seed | Jason's term for a youth possessing extraordinary innate aptitude to become a knight (e.g., his astonishment at watching Ron practice precision strength control). |
| 預備隊員 | Reserve Member | Newly enlisted member of the Territory Guard with limited capability; generally assigned logistics duties (hauling arrows, fetching weapons, helping Formal Members don armor) rather than frontline combat, unless they advance to Formal Knight within six months. |
| 正式隊員 | Formal Member | Full-fledged combat member of the Territory Guard tasked with frontline defense against Aberrant Beasts. |
| 騎士學徒 | Knight Apprentice | Newly recruited youth training in the Territory Guard (also shortened to `學徒` / apprentice). |
| 統領 | Commander | Commanding officer of the Territory Guard (held by Corbett). |
| 巡邏隊 | Patrol Squad | Territory Guard patrol unit assigned to inspect suspicious locations and watch for cultists inside Sis Territory. |
| 副統領 | Deputy Commander | Second-in-command officer of the Territory Guard (held by Popescu, Page, and Waynes). |
| 首席教官 | Chief Instructor | Head training instructor of the Territory Guard (held by Pierce). |
| 寒冰呼吸法 | Frost Breathing Method | Sis Territory's knight inheritance breathing technique (also shortened to `寒冰呼吸` / Frost Breathing); cannot be taught directly by ordinary knights and must be received in the Inheritance Chamber beneath Fort Sis. Rapidly drains bodily reserves if practiced without Fire-Kindling Potion and sufficient meat. |
| 騎士傳承 | Knight Inheritance | Transcendent breathing method and knightly lineage passed down to incoming Knight Apprentices inside the Lord's Castle. |
| 元素律動 | Elemental Rhythm | Wave-like rhythmic pulse sensed inside the ceaseless cold radiating from the blue iceberg in the Inheritance Chamber. |
| 燃火藥劑 | Fire-Kindling Potion | Glowing, perpetually warm alchemical potion stored in near-unbreakable glass vials; required to prevent frost devouring/assimilation when practicing *Frost Breathing* outside the Inheritance Chamber's wondrous ice (monthly ration: 2 vials noted in Ch. 13–14, 3 vials in Ch. 25 for apprentices; 5 base for Formal Knights, or exchangeable via Military Merit). |
| 初級騎士 | Junior Knight | Beginning tier of knighthood; Ron notes Uncle Jason is only a Junior Knight and may not fully understand the true nature of Life Energy. |
| 軍功 | Military Merit | Service merit earned in the Territory Guard, exchangeable for resources such as *Fire-Kindling Potion*. |
| 鍊金師 | Alchemist | Craftspeople who forge specialized equipment such as the nearly unbreakable glass vials used to hold *Fire-Kindling Potion*. |
| 太陽聖水 | Sun Holy Water | Rare restorative treasure slated to be auctioned in the Royal Capital during the Midsummer Festival (starting bid: 5,000 Kingdom Gold Coins); sought to heal the bedridden Lord of Sis. |
| 王國金幣 | Kingdom Gold Coin | Official gold currency of the Kingdom of Helius; wards off Evil Spirits and Aberrant Beast Pollution. Knights carry them in combat, where they warp and must be exchanged via the Merchant Guild at less than a 1:1 ratio. |
| 仲夏節 | Midsummer Festival | Midsummer holiday in the Kingdom of Helius; coincides with Sis Territory's annual Aberrant Beast Invasion. |
| 中級騎士 | Mid-Rank Knight | Intermediate knightly tier between Junior Knight and High-Rank Knight; in pure physical stats, a High-Rank Knight is not necessarily stronger than a Mid-Rank Knight. |
| 超凡武器裝備 | Transcendent Arms and Armor | Specialized weapons and armor able to withstand fierce knightly combat; far costlier than Sis Territory's herbs or furs. |
| 秘紋 | Arcane Patterns | Ron's umbrella term for the luminous patterns on his Pure White Sphere of Light (shorthand for Mysterious Rune Patterns). |
| 汙染秘紋 | Pollution Patterns | Arcane Patterns that flooded onto Ron's light sphere when it first transmigrated and lay exposed to the outside world; acts like contamination. |
| 人體秘紋 | Body Patterns | Arcane Patterns representing the native 'Ron's' body and memories; accurately reflects physical state and can be manipulated in reverse to alter it. |
| 身體穩固程度 | Body Stability | Ron's hypothesized parameter for how fully his Transcendent Patterns have joined with his Body Patterns; he suspects it may explain how well his body has adapted to transcendent power. |
| 紋路結合鍵 | Pattern Bond | Ron's tentative term for a connection where a Transcendent Pattern joins with a Body Pattern; older and deeper bonds take more effort to undo. |
| 超凡秘紋 | Transcendent Patterns | Arcane Patterns that appeared on Ron's light sphere while receiving the *Frost Breathing Method* inheritance; tied to the Path of Transcendence. |
| 秩序秘紋 | Order Patterns | Arcane Pattern system associated with the Order faction, counterpoint to Pollution Patterns. |
| 冗餘秘紋 | Redundant Patterns | Extra Arcane Patterns mixed into the *Frost Breathing Method* cluster whose exact function Ron has not yet determined. |
| 奇冰 | Wondrous Ice | Miniature blue iceberg in Fort Sis's underground Inheritance Chamber; lets those who already know a breathing method exists and its principle comprehend it by approaching or touching it. |
| 寒冰劍術 | Frost Swordsmanship | Sis Territory targeted training technique focused on strengthening a practitioner's physical power; requires territory permission to learn. |
| 準騎士 | Quasi-Knight | Trainees/aspiring knights not yet formally inducted as knights who drill Battle Formations on the Territory Guard training ground. |
| 戰陣 | Battle Formation | Tightly ordered military formation drilled by the Territory Guard; provides protection against chaos-induced mutation for non-knights and extra resistance for knights. |
| 戰馬 | Warhorse | Powerful Territory Guard mount whose physical strength is comparable to a Knight, even though it has not mastered unified force. |
| 騎行戰鬥的戰陣 | Mounted Battle Formation | A Battle Formation designed for fighting from horseback; the Malin Merchant Guild is expected to bring Sis Territory its first such formation and its equipment next year. |
| 混亂之源 | Source of Chaos | Supernatural threats such as Evil Spirits and Aberrant Beasts that emit chaos capable of mutating ordinary humans on contact. |
| 新秩序 | New Order | Ron's emerging political ideal of an order whose authority belongs to the system rather than individuals. |
| 秩序之勢 | Aura of Order | Collective protective momentum formed through coordinated drills and strict adherence to laws and formations. |
| 練法 | Conditioning Method | Practical training technique paired with a breathing method (e.g., *Frost Swordsmanship* paired with the *Frost Breathing Method*). |
| 劍勢 | Sword Stance | Poised posture just before a strike launches in *Frost Swordsmanship*, when the body's tissues are fully linked and primed for motion; there are twelve stances in total (First: right arm, right leg, waist — straight thrust; Second: both arms, both legs, torso — rear backswing; Fourth: right arm, left leg, torso; Fifth: Ron's regular training stance; Ninth: already approaches Formal Knight-level unified force, though in practice the First and Second stances alone suffice to reach Formal Knight). |
| 騎士小隊 | Knight Squad | Small combat unit of the Territory Guard, typically five to ten knights configured around a Battle Formation. |
| 原始煉體狀態 | Primitive Body-Refining State | The most basic body-refining state known in Sis Territory (also called `原始法門` / primitive method), triggered by overloading the whole body past its limits so Life Energy actively joins vital functions. |
| 藏火法 | Fire-Concealing Method | Important Territory Guard technique letting an apprentice perform *Frost Breathing* up to five times in a row on a single *Fire-Kindling Potion* while suppressing Life Energy generation so it gradually recovers over roughly half a month; Ron deduces it sustains multiple identical physical states simultaneously, bounded by the potion's finite 'heat' vs. each breath's 'chill'. |
| 運動科學 | Sports Science | Ron's systematic discipline studying the human body, the interplay between body and motion, and their governing laws—framing the entire Path of Knighthood under this umbrella. |
| 微動感知 | Micro-Movement Perception | Ron's training mode for sensing internal force while making only very small movements, performed in the Knight state. |
| 靜止感知 | Stillness Perception | Ron's training mode for sensing internal force while his body remains motionless, performed in the Knight state. |
| 運動感知 | Motion Perception | Ron's training mode for sensing internal force through movement; his daytime training-ground practice avoids assuming the Knight state. |
| 屬性欄 | Attribute Panel | HUD-like analytical framework Ron eagerly plans to develop using his Pure White Sphere of Light's perspective. |
| 框架程式 | Framework Program | Ron's programmer metaphor for the Body Patterns acting as a foundational framework that Transcendent Patterns attach to and extend without replacing. |
| 秘紋程式 | Pattern Program | Compiled Arcane Pattern Program (e.g., *Comprehensive Body-Refining Art*) tracked on Ron's prototype Attribute Panel. |
| 戰技程式 | Combat Technique Program | Ron's proposed Pattern Program for compiling combat techniques, intended to support a third-person perspective and control of additional bodies (Ch. 119). |
| 載體羅恩 | Vessel Ron | Ron's designation for his physical host body on his prototype Attribute Panel list. |
| 學徒總教官 | Head Instructor of the Apprentices | Senior Territory Guard instructor overseeing all incoming Knight Apprentices' collective drills (held by Arnold). |
| 軍法官 | Military Judge | Territory Guard disciplinary officer who administers punishments such as flogging for insubordination. |
| 行刑人 | Executioner | Specialized disciplinary enforcer in Sis Territory who carries out corporal punishments such as flogging alongside the Military Judge. |
| 實戰訓練 | Combat Training | Practical combat drill category in the Territory Guard's apprentice curriculum. |
| 持劍訓練 | Sword-Holding Training | Practical Combat Training drill tied directly to the First Sword Stance of *Frost Swordsmanship*. |
| 震懾光環 | Aura of Dread | Supernatural intimidating aura emitted by Aberrant Beasts (and potent trophies such as Arnold's horn) that tests Knights and Knight Apprentices the instant they make eye contact; the closer one is to transcendence, the stronger its effect. |
| 整勁 | Unified Force | Traditional martial arts concept recalled by Ron from his homeland: integrating every part of the body into a single coordinated force rather than localized muscle strength; matches the underlying essence of holding a Sword Stance and advancing to Formal Knight. |
| 出劍訓練 | Sword-Thrusting Training | Second part of the Territory Guard's Sword-Holding Training, practicing the follow-through strike of each Sword Stance (e.g., straight thrust for the First Sword Stance) against a numbered gridded cloth target. |
| 格布 | Gridded Cloth | Numbered gray cloth target draped across frames along the training ground's edge; ruled like a Go board starting at `(1, 1)` in the bottom-left corner for thrust-accuracy drills. |
| 訓練劍 | Training Sword | Unsharpened practice sword issued to Knight Apprentices for Sword-Holding and Sword-Thrusting Training. |
| 超凡煉體術 | Transcendent Body-Refining Art | Evolved form of the *Comprehensive Body-Refining Art* created by integrating all twelve *Frost Swordsmanship* stances plus a custom stance into a single Pattern Program that circulates unified force anywhere throughout the body. |
| 通用合力定律 | Universal Law of Unified Force | Ron's term (also `通用合力規律`) for the underlying rule governing how transcendent power manifests through unified force inside the body. |
| 完美先行版 | Perfect Advance Edition | Ron's precision training program built on the *Transcendent Body-Refining Art* to calculate and repeatedly preview the ideal unified-force version of everyday actions (walking, sitting, standing). |
| 軍需官 | Quartermaster | Territory Guard logistics officer who issues live weapons, leather armor, and field supplies to departing squads. |
| 首席軍法官 | Chief Military Judge | Senior judicial/disciplinary rank in Sis Territory (held by Waynes concurrently with Deputy Commander of the Territory Guard). |
| 世界真實 | World's Reality | Term used for the underlying harsh reality sensed outside Sis Territory's protective order, inflicting intense mental pressure on those near transcendence; Ron suspects it corresponds directly to the omnipresent Pollution Patterns visible outside the borders. |
| 骨哨 | Bone Whistle | Small whistle worn on a cord beneath the collar by apprentices/squad captains to signal direction changes mid-combat. |
| 荒民 | Wastelander | Morris's term (also `荒野之民` / people of the wilderness) for the freakishly durable humanoid enemies outside Blackstone Outpost; human in nature yet branded enemies of civilization and order across the Kingdom of Helius and the entire continent for utterly rejecting both. The childlike foes fought by the apprentices were premature Wastelander infants force-grown with evil sorcery. |
| 超凡武器 | Transcendent Weapon | High-value enchanted/specialized weapon (e.g., Morris's pitch-black longsword, weighing 4–5× a standard territory-issued longsword) procured by Sis Territory at great cost. |
| 秩序之力 | Power of Order | Collective protective force bound to a knight's adherence to oaths and promises; depleted when an individual breaks a vow, weakening the entire squad's resistance against Evil Spirits and Aberrant Beasts. |
| 聽勁 | Listening to Force | Traditional martial arts concept referenced in the Ch. 47 title describing acute tactile sensitivity to minute shifts in an opponent's force/resistance (achieved by Ron through maintaining Sword Stance unified force). |
| 勁力疊加之法 | Force Stacking | Ron's newly discovered application of unified bodily force: rapid changes stack force beyond a single body's unified force, multiplying its effective strength. |
| 超凡自愈 | Transcendent Self-Healing | Extreme regenerative ability displayed by the Wastelander child outside Blackstone Outpost, capable of knitting a shredded heart and reconnecting blood vessels until completely decapitated. |
| 原始巫術 | Primitive Witchcraft | Referenced in the Ch. 49 title for the dark magical art used by the elderly Wastelander (black mist poured into and drawn from wolf corpses). |
| 負能量 | Negative Energy | Ron's hypothesis for the black mist drawn from wolf corpses by the elderly Wastelander. |
| 黑魔法 | Black Magic | Ron's alternate hypothesis for the dark energy wielded by the elderly Wastelander. |
| 邪術 | Evil Sorcery | Morris's term for the dark art used by Wastelanders to prematurely force-grow infants for combat. |
| 文明之敵 | Enemies of Civilization | Continent-wide designation for Wastelanders (alongside `秩序之敵` / Enemies of Order); anyone in the Kingdom of Helius or across the continent who kills a Wastelander earns merit rather than punishment. |
| 秩序之源 | Source of Order | Counterpart to `混亂之源` (Source of Chaos); human civilization, kingdoms, and orderly territories that naturally draw coordinated hostility from Chaos-aligned threats. |
| 混亂陣營 | Chaos Faction | Loose umbrella for forces aligned against order—Wastelanders, Evil Spirits, and Aberrant Beasts—who may fight each other in isolation yet instinctively prioritize attacking any nearby Source of Order. |
| 傳承儀式 | Inheritance Ritual | Reward offered by Waynes for killing each remaining Wastelander elder outside Blackstone Outpost. |
| 混亂之域 | Domain of Chaos | Space-distorting zone (also shortened to `亂域` / chaos domain) formed by the Wastelander elders' black-mist canopy of writhing Pollution Patterns; dulls senses, warps perceived distance, and muffles sound. Limited in area while unlinked to other chaos domains. |
| 隔音結界 | Soundproofing Barrier | Hypothesized magical barrier Ron suspects Waynes used to prevent Kale from overhearing their post-trial conversation. |
| 傳音入密 | Voice Transmission | Traditional *wuxia* martial arts technique (also rendered as *secret voice transmission*) recalled by Ron as an alternate hypothesis for how Waynes isolated their conversation. |
| 邪教徒 | Cultist | Hostile enemy force blurted out by Instructor Morris alongside Aberrant Beasts during the sudden southern raid near Blackstone Outpost (Ch. 56). |
| 守備部隊 | Garrison Troops | Defensive garrison branch of the Territory Guard; most Knight Apprentices who fail to advance into Formal Knights become garrison soldiers and serve at least five years according to their own choice. |
| 文書 | Official Document | Official paperwork or contracts; in Town of Sis, the word "book" (`書`) immediately makes ordinary townsfolk think of official documents rather than bound books (`書籍`), which are shunned as wizard-related taboos. |
| 巫師 | Wizard | Legendary transcendent beings referenced in folk lore; Aunt Mary claims books were invented by wizards and that anything connected to wizards attracts Evil Spirits. |
| 大騎士 | Great Knight | Knightly rank held by the First Lord of Sis over two hundred years ago when he received his frontier fief. |
| 巫師遺寶 | Wizard Relic | Treasure/relic left behind by wizards; the First Lord of Sis possessed one able to dispel Evil Spirits over a vast area, though frequent use led to a grim end. |
| 巫師遺物 | Wizard Artifact | Term used by Aunt Mary for remnants/items left by wizards that draw Evil Spirits and bring misfortune. |
| 赫琉斯秩序 | Order of Helius | Collective order of the Kingdom of Helius; lords across the kingdom agreed that newly opened land brought into the Order of Helius would be formally recognized as theirs. |
| 東方血統 | Eastern lineage | Heritage shared by many Sis Territory residents whose ancestors fled westward from the fallen Kingdom of Gustala in the east; Ron's father carried him as an infant across the wilderness alone from the east. |
| 超凡強化 | Transcendent Enhancement | Attribute Panel metric tracking how many bodily systems tied to the twelve Sword Stances Ron has enhanced (e.g., `12/12` balanced whole-body enhancement). |
| 強化等級 | Enhancement Tier | Ron's three-tier physical enhancement framework: Tier 1 = reaching the natural human peak in at least one attribute (on par with Blue Star's top athletes); Tier 2 = all systems at peak plus at least one pushed past the limit; Tier 3 = all systems pushed to the ceiling allowed by Life Energy / the practitioner's breathing method. |
| 待整理程式 | Programs Pending Organization | Attribute Panel field for techniques whose Arcane Patterns have not yet been compiled into a finished Pattern Program (e.g., *Frost Breathing Method* in Ch. 58). |
| 啟明星 | Morning Star | Mysterious target sought by the Church of World Salvation under a divine oracle; even Bishop Ionel does not know what it actually is, only that the God of Redemption demands it. |
| 神諭任務 | Oracle Mission | Divine mandate undertaken by Bishop Ionel and his expedition from the Church of World Salvation to locate the Morning Star. |
| 救贖之神 | God of Redemption | Deity worshipped by the Church of World Salvation (also invoked as `救贖之主` / Lord of Redemption). |
| 祭司 | Priest | One of the two internal orders/sequences of the Church of World Salvation (alongside Knights); uniquely capable of communing with their deity and channeling Divine Punishment. |
| 神罰 | Divine Punishment | Supernatural judgment invoked in the deity's name by qualified Priests (such as Bishop Ionel). |
| 心靈權杖 | Scepter of the Mind | Foot-long metal short-scepter topped with a cracked white gemstone; ancestral heirloom of Nasar capable of controlling up to six Aberrant Beasts at once before risking overload and shattering. |
| 偽神之國 | Nation of False Gods | Derogatory term used by the Church of World Salvation (e.g., Bishop Ionel) for the Kingdom of Helius. |
| 救贖使者 | Envoy of Redemption | Bishop Ionel's term for members of his Church of World Salvation expedition. |
| 救贖正道 | True Path of Redemption | Core tenet cited in Church of World Salvation doctrine ("must make manifest the true path of redemption"), forbidding disguises. |
| 信鴉 | Messenger Raven | Trained raven used by Sis Territory's knights/guards to scout and relay sightings of Aberrant Beasts in the dark. |
| 大陸六國 | Six Nations of the Continent | Collective geopolitical term for the six major nations on the continent, led in strength by the Empire of Oz and followed by the Kingdom of Helius. |
| 荒民王子之亂 | Wastelander Prince Rebellion | Historical upheaval that weakened the Kingdom of Helius; without it, Helius might already have surpassed the Empire of Oz as the continent's strongest power. |
| 東境大開拓 | Great Eastern Expansion | Anticipated eastward frontier expansion into the vast untamed lands beyond Sis Territory; would place Sis Territory at the centerpiece of kingdom plans. |
| 戰鬥形態 | Combat Form | Mutated battle state entered by most Aberrant Beasts after prolonged fighting (e.g., a thick-hided, feathered meat-sphere bristling with venomous, fanged tongue-like tentacles); shrugs off anything short of a Transcendent Weapon and costs several times more to kill. |
| 超凡感知 | Transcendent Perception | Also called `超凡直覺` (*Transcendent Intuition*); the core breakthrough threshold of a High-Rank Knight, detaching awareness beyond the physical body to perceive every detail across roughly twenty paces in every direction. |
| 淨肉 | Purified Meat | Edible meat harvested from Aberrant Beast limbs/carcasses and purified; yields 5–10× the Life Energy of an equal weight of Fire Beef (comparable to a Mid-Rank Knight vs. a Knight Apprentice). Only obtainable during the annual midsummer Aberrant Beast Invasion, and its transcendent factors gradually fade over time in storage. |
| 蛻變獸 | Metamorphosed Beast | Ultimate form of an Aberrant Beast mutated to its limits; sheds its chaotic body to emerge as the perfected form of a single creature (e.g., the two full-bodied wolf Metamorphosed Beasts five years ago). Nearly at peak strength upon emergence, intelligent enough to target Battle Formation weak points, and capable of overwhelming Formal Knights in formation. |
| 棄絕者 | the Forsaken | People cast out by the entire world and era—known in the wider world as Wizards. Anyone who dares try to become a Wizard meets a tragic end; if unlucky, their entire family dies alongside them. |
| 棄絕者遺物 | Relics of the Forsaken | Artifacts left behind by the Forsaken (Wizards). Anyone may wield them at a cost, though followers of the true gods pay a lighter price (e.g., Nasar suffering only a temporary headache from using the *Scepter of the Mind*). Bishop Ionel identifies Sis Territory's Messenger Ravens as Relics of the Forsaken. |
| 棄絕者後裔 | Descendant of the Forsaken | Lineage descriptor applied to Nasar; grants deep familiarity with the workings and power of Relics of the Forsaken. |
| 荒野之友 | Friend of the Wild | Statuette artifact/relic (`【荒野之友】雕像`) controlled by Bishop Ionel to part and close gnarled Gnarlwood Forest branches silently around his expedition. |
| 寂靜護符 | Amulet of Silence | Stealth/concealment relic (`【寂靜護符】`) channeled by Bishop Ionel alongside the *Friend of the Wild* statuette to slip past Sis Territory patrols. |
| 執事 | Deacon | Internal rank/title within the Church of World Salvation (`救世教`), carrying varying authority depending on the specific duties assigned. |
| 聖劍執事 | Deacon of the Sacred Sword | Higher-tier deacon title within the Church of World Salvation, one step below a knightly order commander. Bestowed temporarily upon Athanasi after enduring a month of hardship alongside Bishop Ionel. |
| 辟火蛛絲布 | Fire-Warding Spidersilk Cloth | Lightweight, fireproof specialty fabric from the Empire of Oz (raw Ch. 71 S2T `闢火蛛絲布`) able to stop any non-transcendent blade; rivals or edges past knight armor. Finished garments must be tailored with matching spidersilk thread and special craft inside the empire. |
| 金幣卡槽 | Gold-Coin Slot | Recessed slots forged into the interior of every suit of armor across the Six Nations of the Continent to hold Kingdom/national gold coins against chaos; notably absent from cultist armor. |
| 呼吸法同步進度 | Breathing Method Sync Progress | Attribute Panel metric tracking how close Ron is to reproducing the exact inheritance state beside the Wondrous Ice (`60%` in Ch. 73). |
| 肉身強化進度 | Physical Enhancement Progress | Attribute Panel metric tracking incremental gains from each bout of physical enhancement (down to `0.01%`). |
| 身體合力進度 | Unified Body Force Progress | Attribute Panel metric tracking Ron's progress toward unifying his body's force to become a Formal Knight (`70%` peak outside knight state; `100%` inside knight state in Ch. 73). |
| 騎士中隊 | Knight Squadron | Mobile combat arm of Sis Territory's Territory Guard, paired with the fixed garrison Quasi-Knights (`固定駐防的準騎士`). |
| 血脈異能 | Bloodline Ability | Supernatural ability awakened or forged at the Mid-Rank Knight stage (e.g., Waynes's sound-isolating speech, Morris's Extreme-Cold Ability); merely an amplification/byproduct of the knight's body and will. |
| 血脈秘法 | Bloodline Technique | A ready-made method a Mid-Rank Knight can use to develop a Bloodline Ability; many are derived from the *Frost Breathing Method*. |
| 寒冰護體 | Frost Body Protection | Bloodline Technique awarded to Ron by Lord Praegus in Ch. 126 in recognition of his talent. |
| 寒冰吐息 | Frost Breath | Bloodline Technique mentioned by Jason as one of the territory's inherited techniques. |
| 永恆之冰 | Eternal Ice | Ice formation in the Inheritance Chamber beneath Fort Sis; an ice crystal condensed from moisture on its surface can carry a trace of its properties. |
| 傳承冰晶 | Inheritance Ice Crystal | Ice crystal condensed from moisture on the Eternal Ice; contact consumes it while passing on a Bloodline Technique such as *Frost Body Protection*. |
| 古斯塔拉劍術傳承 | Gustala Swordsmanship Inheritance | Swordsmanship inheritance kept on an iron plaque, obtained by Praegus from the capital of Helius; only one or two uses remain (Ch. 126). |
| 超凡血脈 | Transcendent Bloodline | Innate or forged transcendent lineage required to advance past Junior Knight; knights without one may forge their own after a second limit-break (`二次破限`) and pass it to descendants. |
| 新晉騎士 | Newly Promoted Knight | Alternate designation for Junior Knight (`初級騎士`) upon condensing a Life Seed. |
| 血繼儀式 | Bloodline Inheritance Ritual | Rumored Royal Capital ritual that transfers a Transcendent Bloodline to an ordinary person at the cost of the life of another person who possesses one. |
| 二次破限 | Second Limit-Break | Breaking past physical/organ limits a second time; lays the foundation for a knight without an innate Transcendent Bloodline to tap into and forge their own bloodline power. |
| 極寒異能 | Extreme-Cold Ability | Bloodline Ability derived from the *Frost Breathing Method* that coats skin in frost so cold it feels like burning fire; in Sis Territory, only Morris and Commander Corbett can push it to that level. |
| 冰冷之觸 | Cold Touch | Morris's Bloodline Ability, derived from the *Frost Breathing Method*. |
| 血脈改造 | Bloodline Modification | Ron's term for the targeted changes the Transcendent Factor makes to the human body when forming a bloodline. |
| 人造超凡血脈 | Artificial Transcendent Bloodline | A Transcendent Bloodline created through a Bloodline Technique inheritance rather than inherited naturally. |
| 王國敕令 | Royal Edict | Official decree of the Kingdom of Helius delivered by the Malin Merchant Guild, proclaiming veneration of the Lord of Radiance. Printed-looking heavy paper topped with the Kingdom of Helius crest (a griffin, blossoms, and framing vines curving like cupped hands). |
| 光輝之主 | Lord of Radiance | True god (`正神`) newly proclaimed for veneration across the Kingdom of Helius by Royal Edict in Ch. 79. Governs light and order; titled *Incarnation of the Great Sun* (`大日的化身`). |
| 正神 | True God | Orthodox/legitimate deity recognized by a kingdom (e.g., the Lord of Radiance), as opposed to false gods or cult deities. |
| 神聖箴言 | Sacred Maxim | Sacred precept/words of the Lord of Radiance (also called `光輝箴言` / *Radiant Maxim*); reciting them wards off and dissolves chaos. Opens with "Resplendent radiance, guard life and shield the spirit..." (`濯濯光輝，保命護靈……`). |
| 光輝箴言 | Radiant Maxim | Alternate name for the Sacred Maxim (`神聖箴言`) of the Lord of Radiance. Temporary effect requiring repeated chanting; collective chanting also shields bystanders from mental pressure. |
| 秩序儀式 | Order Ritual | Territory-wide ritual blanketing Sis Territory that sustains the bedridden Lord of Sis's life. Damage to the western roads and houses by the Church of World Salvation created a breach in the ritual (Ch. 81). |
| 邪神祭司 | Evil-God Priest | Sis Territory's designation for cult priests such as Bishop Ionel of the Church of World Salvation; viewed by Morris as the single greatest remaining threat after the Ch. 82–83 raid. |
| 學者發瘋事件 | Mad Scholar Incidents | Recurring continent-wide phenomenon in which anyone probing the unknown—even under strict precautions—can suddenly go mad; deeper investigations point to the act of research, thought, or crossing a knowledge threshold itself. |
| 邪神法器 | Evil-God Artifact | Artifact used by cultists and associated with an evil god; Monte says one affected Morris during the encounter that killed him. |
| 惑心異能 | Mind-Bewitching Ability | Mind-affecting ability of the Evil-God Artifact that caught Morris off guard during the fatal encounter with two High-Rank Knights. |
| 精神合力進度 | Mental Unified Force Progress | Attribute Panel metric Ron tracks for the integration of his conscious awareness and subconscious processes; he suspects it may relate to advancing to High-Rank Knight. |
| 血脈開化 | Bloodline Awakening | Attribute Panel metric Ron has provisionally set to 1% while he is still learning how bloodlines work. |
| 血脈沸騰 | Bloodline Surges | Periodic flare-ups caused by the Sis Lord family's bloodline disorder. |
| 血脈弊病 | Bloodline Disorder | A hereditary affliction in the Lord of Sis's family; Praegus takes on his children's symptoms and pain. |
| 盛夏之戰 | Mid-Summer War | The territory's recurring summer campaign; Praegus says there will be no more after the Radiant Maxim draws the Church's attention (Ch. 109). |
| 汙染秘紋總量 | Total Pollution Patterns | Attribute Panel metric tracking the quantity of Pollution Patterns attached to Ron's body; now meaningful because the Radiant Maxim can reduce it. |

---

| 石堆 | Stone Cairn | Small mound of stones built over a grave by the deceased's relatives as their final farewell; a tradition from Gustala that became a distinctive local custom in Sis Territory. |
| 卓越的戰士 | A Distinguished Warrior | Official posthumous appraisal on a gravestone, recognizing the deceased as a Formal Knight and acknowledging their strength and achievements. |
| 忠誠的戰士 | A Faithful Warrior | Official posthumous appraisal generally given to a Quasi-Knight who died in service. |

| 另類淨化儀式 | Unusual Purification Ritual | Ron's term for the Lord of Sis's apparent ability to remove Pollution Patterns from people and man-made objects. |
| 虛力對抗 | Force-Control Sparring | Knight training drill that develops unified-force control; Abe says he mastered total-body unified force during this drill (Ch. 111). |

| 初級透視 | Basic Clairvoyance | An ability produced by Ron's Pollution Pattern experiments; lets him see through obstacles when a continuous spatial path remains between his eyes and the target, but cannot see into a fully sealed container. |
| 劍心通明 | Sword Heart Clarity | Ron's heightened intuitive understanding of an opponent's body and movements, formed by analyzing sensory and spatial information during combat (Ch. 125). |
| 奕劍術 | Strategic Swordplay | A swordfighting approach that links attacks to guide an opponent's movements, maximize their exertion, and create openings (Ch. 125). |

| 屬性介面視覺化 | Attribute Panel Visualization | Ron's project to project his Attribute Panel from his true-body light sphere into his host body's field of vision using the cross-dimensional transmission properties of Pollution Patterns; the initial implementation can distort, garble, or shift colors. |
| 幻光 | Illusory Light | One of the supernatural abilities Ron developed through his early experiments with Pollution Patterns. |
| 減輕重量 | Weight Reduction | A basic ability Ron suspects may be common to Transcendent Weapons: it reduces a weapon's weight without reducing its mass or impact inertia. |
| 高頻震盪 | High-Frequency Vibration | Morris's Transcendent Longsword's active ability, allowing the blade to cut through hard materials with little resistance; Ron can sustain it for about two breaths with his current Life Energy. |
| 聖光啟迪 | Holy Light Enlightenment | Rite/process Theodore offers Ron to comprehend the essence of the Holy Light and master it at its root; Theodore claims Ron is the only person he has met who meets its requirements. |
| 世界之怒 | Wrath of the World | Hostile manifestation of the Holy Light described by Theodore, shifting light into a light-devouring mass of twisted shadow. |
| 龍嘯秘劍 | Dragon-Roar Secret Sword | Classic Transcendent Weapon forged by a master swordsmith from the interior of the Kingdom of Helius, recognized in Ron's hands by Foss in Ch. 164; reportedly paired with its own specialized swordsmanship, though difficult to obtain. |
| 第一元老 | First Senator | Title of the Knight Order's Chief Knight (`首席騎士`), held by Osric. |
| 元老 | Senator | Full member of the Knight Order's Senate (Great Knights automatically; nominated High-Rank Knights hold secondary voting rights). |
| 開拓派 | Expansionist Faction | Political faction in the Kingdom of Helius advocating eastward expansion into the former lands of Gustala. |
| 近衛統領 | Commander of the Royal Guard | Commander of King Magnus's personal guard in the Kingdom of Helius; held by Great Knight Louis. |
| 領民自決 | Domain Self-Determination | Right encoded in the laws of the Kingdom of Helius allowing ordinary commoners to resist or even expel their lord; acts as a royal check on lords and a safety valve for grassroots friction. |
| 共生印記 | Symbiotic Mark | Ice-blue mark linking Ron and the transcendent creature in a fragile symbiotic/synchronized state maintained by Ron's Life Energy; first appeared as a ring on his right index finger, then moved by Ron to his right palm as a sideways figure-eight loop. |
| 血脈契約 | Bloodline Contract | Ron's initial guess for the bond formed when the transcendent creature bit his finger, vanished, and left an ice-blue ring-shaped mark behind. |
| 黑暗視覺 | Darkvision | Enhanced vision granted by *Frost Body Protection* that lets Ron see clearly even in a completely unlit sealed room, with objects appearing in a distinct dusk-like tint. |
| 剛體 | Rigid Body | Ron's name (from pre-transmigration physics) for the underlying ability behind *Frost Body Protection*'s lack of breathing requirement and metallic impact response. |
| 類剛體狀態 | Quasi-Rigid State | State triggered under *Frost Body Protection* when struck above a certain speed: force transmits through the body without attenuation, preventing internal injury or piercing of the skin. |
| 類剛體秘法 | Quasi-Rigid Body Secret Art | Secret art inheritance obtained from the transcendent creature; Ron views it as the advanced form of *Frost Body Protection* and expects mastering it (at 100% Bloodline Awakening) to grant flight and extreme-cold abilities. |
| 優秀準騎士培養計劃 | Elite Quasi-Knight Training Program | Territory initiative selecting young, talented Quasi-Knights for intensive training and extra monthly resources (Ch. 186). |
| 王國學者 | Kingdom Scholar | A Scholar certified by the Kingdom of Helius; assigned at least one High-Rank Knight bodyguard each by the royal family and the Knight Order and granted broad access to archives, ruins, relics, and resources, in exchange for reporting all movements, constant escort, and partially assigned research (Ch. 189). |
| 三級合作伙伴 | Tier-3 Partner | Entry-level collaborator status in the Malin Merchant Guild, typically extended to Quasi-Knights, with Tier-2 and Tier-1 above it (Ch. 190). |
| 標準天才培養協議 | Standard Prodigy Training Agreement | Malin Merchant Guild contract under which the guild first funds and trains a prodigy up to Mid-Rank Knight with zero obligations (failing to reach it counts as the steward's fault); obligations begin only after advancement, scaling with evaluation and taking personal preference into account (Ch. 190). |
| 移籍費 | Transfer Fee | Customary fee paid by large cross-territory organizations to a local lord to change a recruit's registered status from territorial subject to freeman; unwritten in kingdom law, yet backed by the lord's legal right to refuse outside recruitment. |
| 退籍費 | Exit Fee | Local registry-release fee an ordinary territorial resident would have to pay to leave on their own. |
| 追隨者 | Retainer | Allowed companion under a Malin Merchant Guild partner's contract privileges (a Tier-3 Partner may bring up to four retainers, with the guild handling their transfer arrangements as well). |
| 自由民 | Freeman | Legal status of a citizen not bound to a specific feudal territory's registry. |
| 神聖之力 | Sacred Power | Divine power channeled by priests of the Lord of Radiance (e.g., Bishop Benedic) during sacred contract-witnessing rituals. Infused into sealed contract sheets, making them light, remarkably tough, and capable of blocking several fatal blows until the power fades (Ch. 193). |
| 神聖契約 | Sacred Contract | Formal agreement witnessed by a priest of the Lord of Radiance and infused with *Sacred Power*. Functions as a rechargeable, synced defensive item across matching copies—infusing Sacred Power into one copy shares it with the holder's copy. Its primary purpose is raising the cost of breach: sufficient Sacred Power makes a violator recognizable as a cultist and liable to be executed on sight by priests or clergy of the Lord of Radiance (Ch. 199). |
| 同心指環 | Unison Ring | Silver-gray communication/tracking ring imitated by scholars from ancient Wizard Artifacts (one master ring paired with multiple sub-rings). Rubbing the triggering arcane pattern alerts the master-ring holder and reveals the wearer's location (Ch. 196). |
| 封印秘匣 | Arcane Sealing Casket | Transcendent wooden casket carried by Steward Conrad that feels almost as though it is breathing; used to safely seal and store potent miniature secret-sword inheritances from the Gustala Swordsmanship Research Society (Ch. 196). |
| 龍嘯秘劍傳承 | *Dragon-Roar Secret Sword* Inheritance | Miniature pitch-black, two-finger-joint-long sword vessel crafted by the Gustala Swordsmanship Research Society. Extremely dangerous while ownerless, it binds to a specific inheritor once inserted into the flesh of their sword arm until touching the bone, imparting high-frequency vibration techniques directly to the wielder without requiring a specific Transcendent Weapon (Ch. 197). Also doubles as a potent direct-damage artifact whose destructive power scales with its remaining inheritance power (Ch. 198). |
| 直傷型法器 | Direct-Damage Artifact | Offensive artifact category exemplified by the bound miniature *Dragon-Roar Secret Sword* inheritance vessel—described by Conrad as the Gustala Swordsmanship Research Society's final trump card for inheritors (Ch. 198). |
| 王國法典 | Kingdom Code | Law code of the Kingdom of Helius. Updated a dozen-odd years prior to Ch. 201 to stipulate that while a lord cannot arbitrarily expel a subject, a subject holds the right to choose whether to leave the territory (Ch. 201). |
| 血脈詛咒 | Bloodline Curse | Hereditary backlash afflicting the Lord of Sis's bloodline; grants transcendent power early at the cost of progressive physical torment and shortened lifespan unless the bearer advances to Great Knight (Ch. 202). |
| 秩序陣營 | Order Faction | Collective camp of human nations and orderly civilizations standing in opposition to the Chaos Faction (Ch. 205). |
| 信標任務 | Beacon Mission | Enduring daily mission for Formal Knights of the Territory Guard: carrying specially made beacons to designated sites outside Sis Territory (at least sixteen on Ron's first outing) to extend territorial order slightly outward and lay groundwork for future expansion (Ch. 209). |
| 信標 | Beacon | Specially crafted marker placed beyond a territory's borders to slightly extend territorial order ahead of road construction and formal expansion (Ch. 209). Takes the form of a finely crafted, half-arm-long iron miniature of a clock tower (Ch. 210). Originally used Kingdom Gold Coins before switching to refined-iron landmark models to cut costs; lasts roughly half a month without territorial order support, or over a year for the beacons closest to the territory (Ch. 211). |
| 秩序之物 | Object of Order | Term for any object imbued with the Power of Order and processed by civilization (such as Kingdom Gold Coins or iron miniature models of the Central Clock Tower) that qualifies to serve as a Beacon (Ch. 211). |
| 巡視清理任務 | Patrol-and-Clearing Mission | Ongoing mission category pushing Formal Knights' patrol zone outside territorial borders, adding the duty of clearing out anything in the surrounding wilds that might threaten Sis Territory (Ch. 209). |
| 超凡異獸 | Transcendent Aberrant Beast | Rare, innately intelligent transcendent beasts encountered in the wilderness (one of the three major wilderness threats alongside Wastelanders); common during Sis Territory's early settlement, now sometimes unseen for decades (Ch. 209). |
| 秩序之光 | Light of Order | Concentrated light formed by Transcendent Patterns on a Transcendent Weapon; capable of clashing with and breaking down the chaotic essence of a Source of Chaos at the arcane-pattern level, though doing so accelerates wear on the weapon (Ch. 212). |
| 龍嘯之力 | Dragon-Roar Force | Transcendent vibrational force unleashed by a Dragon-Roar Secret Sword; virtually unstoppable against physical matter such as withered-vine Sources of Chaos (Ch. 213). |
| 鍊金火種 | Alchemical Kindling | Specialized fire-starter composed of tiny pellets slightly smaller than grains of rice stored in a potion vial; ignites via sharp percussion (e.g., striking with the flat of a blade) to light processed torches inside a Domain of Chaos (Ch. 218). |
| 荒民戰士 | Wastelander Warrior | True Wastelander combatant tempered in blood and fire (distinct from puppet-warriors force-grown with evil sorcery). Possesses matted brown hair, beast-like transcendent instincts, immense strength exceeding a Mid-Rank Knight's, and skin impervious to ordinary weapons (Ch. 219). |
| 荒民長老 | Wastelander Elder | Elder of the Wastelanders who oversees blood-seeping altar rituals inside a Domain of Chaos, guarded by Wastelander Warriors (Ch. 219). Sex: Male (`he/him`, confirmed by `他` in Ch. 224). Named Gianhamonos (`吉安哈摩諾斯`) in Ch. 229. |
| 原始超凡武器 | Primitive Transcendent Weapon | Crude weapon hewn from natural transcendent materials (e.g., the Wastelander warrior's greataxe). Matches civilized Transcendent Weapons in material durability without possessing their active transcendent abilities (Ch. 220). |
| 煙氣鎧甲 | Smoke Armor | Protective black-smoke armor forged by the Wastelander Elder's secret art in Ch. 224 after draining a fallen Wastelander warrior's corpse to dry bones; its wisps merge with the surrounding darkness and pull back together after being struck by a Transcendent Weapon. |
| 勇毅爆發 | Outburst of Valor | Short-lived surge technique used by Wastelander Warriors (e.g., Dadanai in Ch. 228) driven by Pollution Patterns rather than an ordered protective spell. Grants a burst of speed and force for roughly a single decisive wave, then erodes the user and leaves them weakened. |
| 意念合一 | Unity of Mind and Will | Mid-Rank Knight training focus and key threshold for advancing to High-Rank Knight (Ch. 231). Pairing focused intent with sufficient Power of Order and clear memory of the outside world enables tearing open and exiting a Domain of Chaos. |
| 神域 | Divine Domain | Term used by Bishop Ionel and Elder Tam's Wastelanders for the domain the Wastelanders were tasked with shaping under Ionel's plan before launching their attack (Ch. 238). |
| 迷霧世界 | Mist World | Term for a true, permanent Domain of Chaos such as the one at the core of the Dreaming Forest, contrasted with temporary domains created by drawing on its power with evil sorcery (Ch. 248). |
| 秩序之陣 | Formation of Order | Defensive military formation of more than ten Quasi-Knights; unsuitable for fighting a single enemy directly, yet provides the strongest Order protection and prevents morale collapse outside territorial borders (Ch. 248). |
| 寒冰射線 | *Frost Ray* | Eugene's Bloodline Ability: fires two laser-like frost beams from between his brows, exploding into ice mist that freezes an Aberrant Beast's gestation cavity, slows regeneration, and turns its bones brittle—at the cost of nearly exhausting his Life Energy in one burst (Ch. 251). |
| 金榛酒 | Goldhazel Liquor | Rich, fiery liquor imported by the Malin Merchant Guild; favored over territory-brewed ale by Territory Guard soldiers (Ch. 251). |
| 多普勒測速法 | Doppler Velocimetry | Physics method from Ron's homeland (Blue Star) used to calculate an approaching force's speed and ETA from the shifting intervals between consecutive bone-whistle blasts (Ch. 252). |
| 超凡戰技 | Transcendent Combat Technique | Upper-tier combat technique mentioned by Monte in Ch. 253 as one of the few factors capable of creating a real gap between Mid-Rank Knights with solid fundamentals. |
| 超凡防具 | Transcendent Armor | Rare defensive gear capable of resisting Transcendent Weapons; absent from Sis Territory's Merit redemption list in Ch. 258, leading Ron to speculate it is either strategically restricted or split into cheap/weak and prohibitively expensive tiers. |
| 荒野大神 | Great God of the Wilderness | Deity worshipped by the Wastelanders; credited with granting them the transcendent gift of creating Divine Domains, though lacking overt miracles like those of the God of Redemption (Ch. 261). |
| 神域之力 | Power of the Divine Domain | Force permeating a true Divine Domain forged by divine power. False Divine Domains (`偽神域`) crafted by Wastelanders or the Church of World Salvation cannot endure unless assimilated by genuine Power of the Divine Domain (Ch. 261). |
| 偽神域 | false Divine Domain | Temporary Divine Domain created by Wastelanders or the Church of World Salvation without a connection to genuine Power of the Divine Domain (Ch. 261). |
| 力場能力 | Force-Field Ability | Transcendent ability wielded by the White Wolf Metamorphosed Beast, capable of generating rigid transparent barriers and firing invisible kinetic/force projectiles (Ch. 264). |
| 聖光使徒 | Apostle of the Holy Light | Designation/title held by Theodore (`西奧多`) for his role as pioneer spreading the Path of the Holy Light in Sis Territory (Ch. 270). |
| 聖光之道 | Path of the Holy Light | Way/doctrine of the Holy Light, equated by Ron with the Path of Order (`秩序之道`) and serving as the prerequisite for gaining the power of the Holy Light (Ch. 270). |
| 聖光印記 | Holy Light Mark | Pale-gold rune mark bestowed by Ron onto the back of another person's hand (first tested on Theodore in Ch. 271–272), delegating a revocable share of his own Holy Light permissions so the bearer can wield the Holy Light without worshiping any deity; the bearer's conduct feeds back into Ron's own Holy Light permissions. |
| 聖光祭司 | Holy Light Priest | Priest who gains the power of the Holy Light through bestowal (`授記`) from an Apostle of the Holy Light rather than bonding directly with the world, paralleling Radiant Priests bestowed by the Lord of Radiance (Ch. 273). |
| 負壓氣旋 / 負壓漩渦 | negative-pressure cyclone / negative-pressure vortex | Eerie phenomenon observed around the seven unfamiliar armored soldiers in the Ruins Forest mist through Ron's true body's perspective: pulls in nearby Pollution Patterns like smoke until carving out a small localized vacuum (Ch. 276). |
| 間域空間 | Interstitial Space | Shadow-like dimension spawned as extradimensional mist ground against Middle-earth; serves as the staging ground and invasion conduit for the mist and the permanent core feeding linked Domains of Chaos (Ch. 282). |
| 迷霧士兵 / 過去之影 | Mist Soldiers / Shadows of the Past | Shadowy echoes of real historical figures from Middle-earth sustained by the extradimensional mist and clinging to fragments of world origin; purging the mist at their core frees that origin back to the world (Ch. 282). |
| 聖療術 | *Holy Heal* | Holy Light healing divine art practiced by Priest Lucas (Ch. 285); rather than mending torn flesh directly, it threads Holy Light along the transcendent circulation path of Life Energy to stabilize the body and preserve a Formal Knight's Life Seed from collapsing. |
| 聖化武器 | *Consecrate Weapon* | Holy Light weapon-blessing divine art practiced by Priest Lucas (Ch. 286); condenses and sublimates Holy Light on a fingertip, coats the blade from base to tip, and stamps a simplified glowing mark near the hilt as an active "shortcut" that damages mist enemies (works on both Transcendent and ordinary weapons). |
| 聖光感知 | Holy Light perception | Focused perceptual state achieved by dulling ordinary senses (sight/hearing) to sense the ambient density of the Holy Light (Ch. 294); reveals that the Holy Light exists everywhere—even thinly within polluted lands. |
| 世界之力 | Power of the World | Underlying world-derived force described by Ron in Ch. 295 as the root essence of all transcendent power and residual Holy Light left after the world's erosion and pollution. |
| 聖光法師 | Holy Light Mage | Ron's speculative term (Ch. 295) for a caster capable of shaping Holy Light directly into runic elements and arcane-pattern symbols, likened to a systematized wizard craft. |
| 聖光祝福 | *Holy Light Blessing* | New balanced Holy Light divine art created by Ron in Ch. 296 by building a Holy Light circulation loop fitted to Life Energy along blood-vessel resonance nodes; preserves peak physical condition and expends stored Holy Light to recover as condition declines. |
| 聖印 | Sacred Seal | Customized, permanent bond between an Apostle of the Holy Light and the world (Ch. 298). Broadens the concept of the Holy Light Mark (`聖光印記`): can either delegate Holy Light permissions to another (as with Theodore's seal) or lock in a divine art's fixed casting sequence as a single-tap "shortcut" (as with Ron's *Mass Blessing* seal). Permanently occupies a share of the Apostle's Holy Light permissions and reduces summoning efficiency/output power for the remainder. |
| 生命力場 | Life Force Field | Transcendent field awakened upon advancing from High-Rank Knight to Great Knight (Ch. 301). Requires a flawless body; lasting physical damage either prevents advancement entirely or leaves a critical flaw in the Life Force Field during same-tier combat. |
| 意志-勇氣 | *Will – Courage* | Willpower milestone/theme introduced in the Ch. 303 heading as Ron recognizes his willpower deficit compared to locals, resolves to be brave rather than shrink back, and jumps his Mental Unified Force Progress from 71% to 85% while comprehending genuine Dragon-Roar Force without activating his Transcendent Weapon's effect. |
| 集眾之路 | Path of Gathering the Masses | Ron's long-term path/strategy mentioned in Ch. 304 of rallying followers, winning hearts, and building prestige among promising knights who forge their will in battle. |
| 分機 | extension | Ron's phone/office metaphor in Ch. 308 for mortal vessel bodies branching off his true-form light sphere core—envisions controlling other bodies besides 'Ron' in the future. |
| 永動恢復 | Perpetual Recovery | Trait unlocked in Ch. 309 once Ron's overflowing mental consciousness surpasses the amount required to pilot 'Ron': continuously draws fatigued consciousness back into his true form to recover while cycling fresh shares in, preventing burnout as long as a single blow doesn't shatter all shares inside the body at once. |
| 真·全局視角 | True Global Perspective | Ron's detached vantage point overflowing beyond the physical vessel of 'Ron' (raw Ch. 310 S2T `全域性`), enabling him to observe body-mind margins directly and dramatically accelerating both mental and bodily unified-force progress. |
| 汙染秘紋應用存檔 | Pollution Pattern Application Archive | Dedicated, regularly maintained region on Ron's true form's surface where he archives compiled Pollution Pattern applications—including the retired hand-built Attribute Panel and the *Clairvoyance* structure—after gaining permanent true body's perspective (Ch. 315). |
| 汙染秘紋素材庫 | Pollution Pattern Material Library | Ron's reframing (Ch. 315) of the millions of ambient Pollution Patterns clinging to his true form's surface once he can purify them with Holy Light: a controllable repository to draw experimental materials from instead of risking fresh external infection. |
| 軀體操控模式 | Body-Control Modes | Formalized suite of three body-control modes developed by Ron in Ch. 319: Full Mode (`完全模式`), Sleep Mode (`休眠模式`), and Anti-Polygraph Mode (`反測謊模式`). |
| 完全模式 | Full Mode | Body-control mode formalized by Ron in Ch. 319 (also written `完全操控模式` in Ch. 320): pours a full share of consciousness (relative to the body's needs) into 'Ron' for unhindered combat or training; parallels Full Immersion Mode (`完全代入模式`). |
| 休眠模式 | Sleep Mode | Body-control mode formalized by Ron in Ch. 319: lets the body sleep while consciousness stays active in his true form, watching outside and ready to switch back to Full Mode instantly; parallels Standby Mode (`待機狀態`). |
| 反測謊模式 | Anti-Polygraph Mode | Body-control mode developed by Ron in Ch. 319: deliberately lowers conscious engagement to suppress instinctive physical tells against High-Rank Knights' perception. |
| 聖光符文 | Holy Light Rune | Luminous rune forming the essence of the power of the Holy Light when viewed through the Holy Light's perspective; counterpart to Pollution Patterns (`汙染秘紋`) (Ch. 323). |
| 世界的敵人 | Enemy of the World | Designation applied to any wielder of evil sorcery who enlarges the share of the world's origin controlled by extradimensional forces, even though analyzing Pollution Patterns can carry a delayed positive effect once digested (Ch. 323). |
| 神恩 | Divine Grace | In the Lord of Radiance's faith system, the "recorded wage" or ledger credit priests accumulate by walking the Path of the Holy Light and increasing His Holy Light permissions; spent when petitioning the Lord of Radiance for direct intervention or new divine arts (Ch. 325). |
| 光輝之主的注視 | Gaze of the Lord of Radiance | Vast descending presence/will of the Lord of Radiance from the direction of the sun, normally sensed only when becoming a priest (Ch. 326). |
| 世界資料庫 | World Database | Term introduced in Ch. 328 (TW S2T `資料庫` → `數據庫`) for the vast, command-queried repository of world-feedback information revealed by the new Holy Light detection divine art when viewed through the Holy Light's perspective—recording every past interaction a target has had with the world. |
| 改變現實 | Altering Reality | Abstract transcendent divine power / authority concept introduced in the Ch. 331 title; represents moving beyond `Query` commands on the World Database to `Modify`, `Delete`, and `Insert` operations capable of rewriting history. Plain Title Case (not a castable divine art). |
| 學者詛咒 / 求知詛咒 | Scholar's Curse / Curse of Seeking Knowledge | Recurring continent-wide curse hanging over research and probing the unknown (Ch. 331), linked to the *Mad Scholar Incidents* (`學者發瘋事件`) and *Curse of Knowledge* (`知識的詛咒`). Ron hypothesizes it may be an enemy operation buried inside the World Database like a stubborn virus. |
| 陣營檢測 | *Alignment Detection* | Holy Light detection divine art bestowed by the Lord of Radiance upon Lucas and cast directly by Ron (Ch. 328–333); displays only a faint film of clear light to the caster on Order-aligned subjects, but erupts in a sky-splitting pillar of repulsive crimson light visible to everyone when locking onto a hostile target (and reveals negative Holy Light permissions in the World Database). |
| 聖光原理直覺 | Holy Light Principle Intuition | Tentative intuition Ron begins forming in Ch. 333 as shifting Holy Light Rune forms start aligning naturally with the shape of the Holy Light itself. Plain Title Case. |
| 耀光打擊 | *Blazing Light Strike* | Offensive Holy Light divine art bestowed by the Lord of Radiance upon Priest Lucas in Ch. 334, specifically targeting Mist Soldiers. Condenses golden light overhead into a radiating ring with a growing sun-like core before firing a pure white pillar of light downward that erases clustered Mist Soldiers without leaving a trace. |
| 太陽之力 | Power of the Sun | Transcendent power Ron deduces the Lord of Radiance weaves alongside the Holy Light inside Priest Lucas's *Blazing Light Strike* (Ch. 335). Because Ron has no bond with the Lord of Radiance and cannot directly perceive it, he can only detect its indirect footprint through shifts in the Holy Light—similar to how he cannot perceive the transcendent force behind a knight breathing method without a corresponding Bloodline Technique. Plain Title Case. |
| 聖焰加持 | *Sacred Flame Blessing* | New Holy Light divine art designed by Ron in Ch. 336 (full name *Consecrate Weapon: Sacred Flame Blessing* / `聖化武器·聖焰加持`), created by swapping the new Holy Light form learned from Priest Lucas's *Blazing Light Strike* into *Consecrate Weapon*. Produces a steady golden sacred flame that seamlessly integrates into a Life Energy loop—mending old internal injuries in living tissue and expected to one-shot Mist Soldiers. Can also be adapted to smaller non-weapon items (such as Kingdom Gold Coins) by redesigning the Holy Light loop. Italicized in body text; plain in H1/INDEX. |
| 聖焰火炬 | Sacred Flame Torch | Term introduced in the Ch. 338 title for a Mist Soldier engulfed and burned down to nothing by flaring golden sacred flame after taking a wound or accumulating enough contact from *Sacred Flame Blessing*. Plain Title Case. |
| 混沌領主 | Chaos Lord | Legendary six-winged mutated rank approaching a demigod, attained by the Lord of Sis after sacrificing Waynes in a blood-rune magic circle (Ch. 343). Plain Title Case. |
| 始祖血脈 | Primordial Bloodline | Name the Lord of Sis gives to Ron's awakening frost bloodline in Ch. 343, expressing disbelief that a mere human could rein it in through breathing rhythm. Plain Title Case. |

## 4. Formatting & S2T Repair Notes (排版與繁簡修正備忘)

- Source `69shuba.tw` uses automated Simplified-to-Traditional conversion; verify anomalous Taiwanese vocabulary (`計程車` inside `...的士...`, `發/髮`, `幹/干`, `後/后`, `滑鼠`, `程式`, `記憶體`) against surrounding context before translating.
- Chapter 2 repairs: `波函式` → `波函數` (*wave function*), `不斷默：` → `不斷默念：` (*silently chanted inwardly*), `互相認知` → `互相認識` (*know each other*), `檢視` → `查看` (*read/check*), `大機率` → `大概率` (*almost certainly*).
- Chapter 3 repairs: `挺齊` → `挺起` (*shot upright*), `開啟門` → `打開門` (*pulled the door open* — automated S2T conversion artifact for `打开门`), `我不關` → `我不管` (*I don't care*), `埃了一巴掌` → `挨了一巴掌` (*been slapped*), `最快地速度` → `最快的速度` (*at top speed*), `三步並做兩步` → `三步並作兩步` (*in two long strides*), `溼意` → `濕意` (*dampness*).
- Chapter 4 repairs: `開啟莉雅送來的紙包` → `打開莉雅送來的紙包` (*unwrapped the paper parcel* — automated S2T conversion artifact for `打开`), `最直接地接觸` → `最直接的接觸` (*most direct chance*), `如人人都懼怕危險` → `如果人人都懼怕危險` (*if everyone feared danger*), `不在像` → `不再像` (*no longer like*).
- Chapter 5 repairs: `本土光球` → `本體光球` (*his true-form light sphere*), `進在眼前` → `近在眼前` (*looming right in front of him*), `對他來說一種威脅` → `對他來說是一種威脅` (*a genuine threat to him*), `並未收到直接威脅` → `並未受到直接威脅` (*suffered any direct harm/threat*), `而是隻代入了` → `而是只代入了` (*linked only*), `帶上了VR眼睛` → `戴上了VR眼鏡` (*slipping on a VR headset*), `當然是，否熟練` → `當然是否熟練` (*whether he was any good at it*).
- Chapter 6 repairs: `隻要` → `只要` (*simply by*), `收到了某種未知力量的影響` → `受到了某種未知力量的影響` (*affected by some unknown force*), `這種情況下` → `這種情況` (*that exact predicament*), `一種表面` → `一種表現` (*a manifestation*), `穿越則羅恩` → `穿越者羅恩` (*Ron the transmigrator*), `日積月累地過程中` → `日積月累的過程中` (*accumulated day by day*), `開啟房門` / `大門突然開啟` → `打開房門` / `大門突然打開` (*pulled open the door* / *suddenly swung open* — automated S2T conversion artifact for `打开`), `接下來要的那個人` → `接下來要見的那個人` (*the man he was about to meet*), `支援` → `支持` (*supporting*). Note: `程式` / `程式設計師` / `後臺` / `模組` here are genuine modern programming terms (not S2T glitches).
- Chapter 7 repairs: `訊息` → `消息` (*word/news* — automated S2T artifact), `資訊` → `信息` (*details/information* — automated S2T artifact), `支援` → `支持` (*supporting* — automated S2T artifact), `潮溼` → `潮濕` (*damp*), `雪沒在下了` → `雪沒再下了` (*stopped snowing*), `壓抑著地爭吵聲` → `壓抑著的爭吵聲` (*muffled sound of an argument*), `猜的出來` → `猜得出來` (*figure out*).
- Chapter 8 repairs: `應該超凡之力` → `應該是超凡之力` (missing `是`, *ought to be a manifestation of transcendent power*), `那超凡之力又什麼？` → `那超凡之力又是什麼？` (missing `是`, *then what is transcendent power?*), `搧風` → `扇風` (TW variant for *fanning*, alongside `扇出來的風` right after it), `侷促` → `局促` (*awkward / ill at ease*).
- Chapter 9 repairs: `屋內內` → `屋內` (duplicated `內`, *inside the cottage*), `手上了力量` → `手上的力量` (`了` → `的`, *strength in his hands*), `再將` → `在將` (homophone typo, *by the time he finished*), `挑了起來` → `跳了起來` (homophone typo, *sprang right up*), `佔據上方` → `佔據上風` (homophone typo, *with a clear head / regained the upper hand*), `人體本體的控制` → `人體本能的控制` (typo echoing the earlier line, *instinctive bodily control*).
- Chapter 10 repairs: `又什麼人有資格談公平呢` → `又有什麼人有資格談公平呢` (missing `有`, *who had any right to speak of fairness?*), `訊息` (4×) → `消息` (automated S2T artifact for *news/word*), `機率` / `大機率` → `概率` / `大概率` (automated S2T artifact for *odds/almost certainly*), `儘管他所有猜測` → `儘管他有所猜測` (transposed typo, *even though he had his suspicions*), `如何不加改變的話` → `如果不加改變的話` (typo `如何` → `如果`, *if nothing changed*), `一個只著輕甲計程車兵` → `一個只著輕甲的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *a soldier wearing only light armor*).
- Chapter 11 repairs: `這三隻隊伍` → `這三支隊伍` (`隻` → `支` measure word typo for *three columns*), `沒在鋪新的了` → `沒再鋪新的了` (`在` → `再` homophone typo, *stopped laying fresh flagstones*), `那位帶著羅恩等人進來計程車兵` → `那位帶著羅恩等人進來的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *the soldier who led Ron and the others in*), `未帶頭盔` → `未戴頭盔` (`帶` → `戴` homophone typo, *without a helmet*), `將頭盔面罩拉下` (contextualized as *flipped open their helmet visors* to align with `合上面罩` *snapped their visors shut* later in line 63), `楞了一下` → `愣了一下` (*blinked in surprise*), `大機率` → `大概率` (automated S2T artifact for *almost certainly*), `將西斯堡所在的矮山，又向東北而去` → missing verb (`環繞` / *curving around*, confirmed by the following line's `圈在`).
- Chapter 12 repairs: `城邦主樓` → `城堡主樓` (typo, *castle's main keep*), `只能需要在領主城堡接受傳承` → `只能在領主城堡接受傳承` (redundant `需要`), `眼下這種情況下` → `眼下這種情況` (extra `下`), `虛託` → `虛脫` (homophone typo, *completely drained*), `夏多` (2×, lines 41 & 43) → `羅恩` (*Ron* — author name slip from another protagonist), `佇列` → `隊列` (Taiwan S2T artifact for `队列`, *column/line*), `一眾` → `一眾人` (missing `人`), `階段` → `階梯` / `台階` (typo, *steps*), `迴圈` → `循環` (automated S2T CS mapping for *cycle*), `甫一齣現` → `甫一出現` (automated S2T homograph bug `出` → `齣`, *the moment it appeared*), `淵源不斷` → `源源不斷` (homophone typo, *endless stream*).
- Chapter 13 repairs: `提到一定程度` → `提高到一定程度` (missing `高`, *risen to a certain degree*), `大機率` → `大概率` (automated S2T artifact for *almost certainly*), `真正門檻` → `真正的門檻` (missing `的`, *the real threshold*), `明天盛夏` → `明年盛夏` (typo `天` → `年`, *next midsummer's Aberrant Beast Invasion*), `佇列` → `隊列` (Taiwan S2T artifact for `队列`, *formation/column*).
- Chapter 14 repairs: `放下吧` → `放心吧` (typo, *don't worry*), `叮鈴鈴地清脆聲音` → `叮鈴鈴的清脆聲音` (`地` → `的`), `比其他這個初來乍到者` → `比起他這個初來乍到者` (typo, *compared to a newcomer like himself*), `開啟看看吧` / `開啟袋子` → `打開看看吧` / `打開袋子` (automated S2T conversion artifact for `打开`), `躺著地五根` → `躺著的五根` (`地` → `的`).
- Chapter 15 repairs: `訊息` (2×) → `消息` (automated S2T conversion artifact for *news/word*), `別想太擔心了` → `別太擔心了` (typo, *don't worry too much*), `中級其實` → `中級騎士` (homophone typo, *Mid-Rank Knight*), `對此確實知之甚深` → `對此卻是知之甚深` (homophone typo `確實` → `卻是`, *however, knew it well*).
- Chapter 16 repairs: `向福斯一樣` → `像福斯一樣` (homophone typo `向` → `像`, *just like Foss*), `本體光圈` → `本體光球` (typo `圈` → `球`, *true-form light sphere*), `反應` (4×, lines 41, 59, 75, 77) → `反映` (homophone typo, *reflect*), `集中的其中一個` → `集中到其中一個` (typo `的` → `到`, *focused on one*), `同時發生的聯動` → `同時發生了聯動` (typo `的` → `了`, *linked together at once*), `從來開始` → `從頭開始` (typo, *from scratch*), `逕自` → `徑自` (variant, *straight / without another word*).
- Chapter 17 repairs: `只准備` → `只準備` (variant `准` → `準`, *planned only to*), `開啟房門` / `開啟門` → `打開房門` / `打開門` (automated S2T conversion artifact for `打开`), `即便在執行` → `即便再執行` (homophone typo `在` → `再`, *even if he ran it again*), `名為【寒冰劍術】鍛鍊技巧` → `名為【寒冰劍術】的鍛鍊技巧` (missing `的`).
- Chapter 18 repairs: `難道遇見` → `難得遇見` (typo `道` → `得`, *rarely / for once met*), `佇列` (4×) → `隊列` (Taiwan S2T artifact for `队列`, *drill formations*), `大機率` → `大概率` (automated S2T artifact for *almost certainly*), `明明傑森明明` → `明明傑森` (duplicated `明明`), `蓋應` → `蓋因` (homophone typo, *because*), `戰場上計程車兵` → `戰場上的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *a soldier on the battlefield*).
- Chapter 19 repairs: `佇列` → `隊列` (Taiwan S2T artifact for `队列`, *front rank/column*), `一種學徒` → `一眾學徒` (typo, *the apprentices*), `模仿者` → `模仿著` (typo, *imitating*), `因為沿著斜坡` → `應該/會沿著斜坡` (typo `因為`, *ought to roll down*), `持劍鍛鍊的會必然會` → `持劍鍛鍊必然會` (extra `的會`), `等帶` → `等待` (homophone typo, *wait for*), `聯絡第一劍勢` → `練習第一劍勢` (homophone typo `聯絡` → `練習`, *practice*), `不想幹的事` → `不相干的事` (homophone typo, *unrelated things*).
- Chapter 20 repairs: `他母親也是一位的正式騎士` → `他母親也是一位正式騎士` (extra `的`, *his mother is also a Formal Knight*), `行不行懂` → `行不行通` (typo, *whether it'll actually work*), `部份` → `部分` (TW variant, *part*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `說這` → `說著` (homophone typo, *with that / as he spoke*), missing `?` after `要不要練寒冰劍術`.
- Chapter 21 repairs: `訊號` (4×) → `信號` (automated S2T artifact for *signal*), `混不受力` → `渾不受力` (typo, *utterly weightless*), `但其實此刻的已經被` → `但其實此刻的他已經被` (missing `他`, *in truth he was firmly pinned*), `資訊` → `信息` (automated S2T artifact for *detail/information*), `把扶著` → `扶著` / `把著` (duplicated/garbled verb, *braced/held*), `如果說只羅恩一個人` → `如果說只有羅恩一個人` (missing `有`, *if Ron alone*), `在自己並沒什麼更好辦法的情況` → `的情況下` (missing `下`, *with no better ideas*), `一半多人` → `一百多人` (typo `半` → `百`, *over a hundred recruits*), `在明顯不過了` → `再明顯不過了` (homophone typo `在` → `再`, *couldn't have been clearer*).
- Chapter 22 repairs: `佇列` (6×) → `隊列` (Taiwan S2T artifact for `队列`, *formation/drill*), `聯絡過多次` → `練習過多次` (homophone typo `聯絡` → `練習`, *practiced many times*), `發現類似的發現` → redundant `發現` (*made a similar discovery*), `生命能量的執行` → `生命能量的運行` (automated S2T CS mapping `运行` → `執行`, *flow/circulation of Life Energy*), `這個反應可是運動` → `可以是運動` (missing `以`, *can be movement*), `點得不同了` → `點得不動了` (homophone typo `不同` → `不動`, *frozen stiff / unable to move*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*).
- Chapter 23 repairs: `地球上` → harmonized to `Blue Star` (author slip in line 71; `藍星` appears six lines later in line 77), `想像` → `想象` (TW variant), `儘可能` → `盡可能` (TW variant). No new named characters, locations, or spells introduced (Justin's unnamed father briefly referenced).
- Chapter 24 repairs: `完全一圈` → `完成一圈` (typo, *finishing a lap*), `一週` → `一周` (automated S2T homograph bug `周` → `週`, *one lap around*), `提羅恩選擇了` → `替羅恩選擇了` (homophone typo `提` → `替`, *chose for Ron*), `區域性` → `局部` (automated S2T conversion bug, *locally*), `並不屬於` → `並不遜於` (homophone typo, *didn't fall short of*), `迴歸` → `回歸` (TW variant), `溼潤` → `濕潤` (TW variant), `身影后` → `身影後` (automated S2T homograph bug `後` → `后`), `訓練專案` (2×) → `訓練項目` (TW S2T artifact for `项目`, *training drill*).
- Chapter 25 repairs: `給每月給` → `每月給` (duplicated `給`), `接過就這麼` → `結果就這麼` (homophone typo `接過` → `結果`, *as a result*), `教練` → `教官` (author slip, *instructor*), `儘可能` → `盡可能` (TW variant), `佇列` → `隊列` (Taiwan S2T artifact for `队列`, *formation*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `最上限` → redundant `最` (*upper limit*), `准備妥當準備` → `準備妥當，準備` (variant `准` → `準`), `開啟，喝下去` → `打開，喝下去` (automated S2T conversion artifact for `打开`, *open it, drink it down*), `說去來` → `說起來` (typo `去` → `起`, *come to think of it*), `反應` (2×, lines 93 & 97) → `反映` (homophone typo, *reflect*). Also harmonized Ch. 25's stated monthly apprentice ration (`三支` / 3 vials) in the glossary alongside Ch. 13–14's 2-vial note.
- Chapter 26 repairs: `雪畫` → `雪花` (typo, *snowflakes*), `挺懂了` → `聽懂了` (homophone typo, *understood*), `支援` → `支持` (automated S2T artifact, *support*), `繞是` → `饒是` (homophone typo, *even someone as seasoned as*), `說提到` → `提到` (redundant `說`, *mentioned*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `剋制` → `克制` (TW variant, *countered/restrained*). No new named characters, locations, or spells introduced.
- Chapter 27 repairs: `訊息` → `消息` (automated S2T artifact, *information/news*), `其他不一定` → `其他人不一定` (missing `人`, *the others don't necessarily*), `這次回到` → `這才回到` (homophone typo `次` → `才`, *finally headed back*), `會和了` → `會合了` (homophone typo `和` → `合`, *rejoined*), `空蕩蕩的獨自` → `空蕩蕩的肚子` (homophone typo, *empty stomachs*), `要是在不能` → `要是再不能` (homophone typo `在` → `再`, *if he still couldn't*), `未必太過清澈了` → `未免太過清澈了` (typo, referencing the meme `清澈的愚蠢` / naive cluelessness), `引數` → `參數` (automated S2T CS mapping, *parameters*), `儘可能` → `盡可能` (TW variant, *as thoroughly as possible*). No new named characters, locations, or spells introduced.
- Chapter 28 repairs: `在這個時間` → `在這個世界` (IME `sj` typo echoing Ch. 27's ending, *in this world*), `好不夠` → `還不夠` (typo, *not nearly enough*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `儘量` → `盡量` (TW variant, *as much as possible*), `升起了火` → `生起了火` (variant/homophone typo, *lit a fire*), `記得帶通過` → `亟待通過` / `等待通過` (garbled typo, *waiting to be re-examined*), `生命能量執行機制` → `生命能量運行機制` (automated S2T CS mapping `运行` → `執行`, *operating/circulation mechanism of Life Energy*). Added `運動科學` (*Sports Science*) and `屬性欄` (*Attribute Panel*); updated `劍勢` note with Fourth Sword Stance emphasis.
- Chapter 29 repairs: `這點羅恩並不意味` → `這點羅恩並不意外` (homophone typo `意味` → `意外`, *Ron wasn't surprised by this*), `最佳化` → `优化` (automated S2T/TW mapping, *optimizing*), `也就說` → `也就是說` (missing `是`, *in other words*), `模版` → `模板` (variant, *template*), `來是人體秘紋發生改變` → `來使人體秘紋發生改變` (homophone typo `是` → `使`, *let the Body Patterns change*), `即時` (3×) → `实时` (automated S2T/TW mapping, *real-time / on the spot*), `即時反應身體狀態` → `即時反映身體狀態` (homophone typo `反應` → `反映`, *reflect his physical state in real time*), `出現視野當中` → `出現在視野當中` (missing `在`, *appear inside his field of vision*), `視覺化面板` / `視覺化` (automated S2T/TW mapping for `可视化`, *visual panel*). Added `框架程式` (*Framework Program*), `秘紋程式` (*Pattern Program*), and `載體羅恩` (*Vessel Ron*).
- Chapter 30 repairs: `儘量` → `盡量` (TW variant, *as much as possible*), `傑森能任務中` → `傑森能在任務中` (missing `在`, *in his missions*), `佇列` (7×) → `隊列` (Taiwan S2T artifact for `队列`, *formation*), `一遍遍的練` → `一遍遍地練` (`的` → `地`, *repeat them over and over*), `難以承受著枯燥的訓練` → `難以承受這枯燥的訓練` (homophone typo `著` → `這`, *couldn't bear this tedious training*), `開啟` (3×) → `打開` (automated S2T conversion artifact for `打开`, *open*), `真正計程車兵` → `真正的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *real soldiers*), `產生的非常濃厚的興趣` → `產生了非常濃厚的興趣` (typo `的` → `了`, *felt a keen surge of interest*). Added characters `Aunt Lishan` (`利珊大嬸`), `Arnold` (`阿諾德`), and `Leland` (`利蘭`), plus terms `學徒總教官` (*Head Instructor of the Apprentices*) and `軍法官` (*Military Judge*).
- Chapter 31 repairs: `開啟` (2×) → `打開` (automated S2T conversion artifact for `打开`, *open*), `收到什麼傷害` → `受到什麼傷害` (homophone typo `收` → `受`, *suffered any injury*), `交個之前去取的利蘭` → `交給之前去取的利蘭` (typo `個` → `給`, *handed to Leland*), `慾言又止` → `欲言又止` (automated S2T homograph bug `欲` → `慾`, *opened their mouths to speak then held back*), `直視畸變獸程度` → `直視畸變獸的程度` (missing `的`), `只畸變獸的一隻角` → `只是畸變獸的一隻角` (missing `是`, *just a single horn*), `矇混過關` → `蒙混過關` (variant, *shrug off*), `十遍` → `十鞭` (homophone typo `遍` → `鞭`, *ten lashes*), `當場磨鍊心智的手段` → `當作磨鍊心智的手段` (typo `場` → `作`, *as a way to temper his mind*), `上位被執行鞭刑` → `上午被執行鞭刑` (typo `位` → `午`, *flogged that morning*), `新專案` → `新項目` (TW S2T artifact for `项目`, *new drill*), `大機率` → `大概率` (automated S2T artifact, *a strong chance*), `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`), `怕了拍` → `拍了拍` (typo `怕` → `拍`, *clapped/patted*). Added terms `行刑人` (*Executioner*), `實戰訓練` (*Combat Training*), and `持劍訓練` (*Sword-Holding Training*).
- Chapter 32 repairs: `那隻角來來自` → `那隻角來自` (duplicated `來`, *that horn came from*), `普通畸變獸震懾光環` → `普通畸變獸的震懾光環` (missing `的`, *ordinary Aberrant Beast's Aura of Dread*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `訊息` → `消息` (automated S2T artifact, *news/revelation*). Added term `震懾光環` (*Aura of Dread*).
- Chapter 33 repairs: `在進行劍勢訓練時會光球表面會自然生成` → duplicated `會` (*naturally appeared on the light sphere*), `假象出來的虛擬能量` → `假想出來的虛擬能量` (homophone typo `假象` → `假想`, *hypothetical virtual energy*), `其反應的本就是` → `其反映的本就是` (homophone typo `反應` → `反映`, *what it reflects*), `變數` → `變量` (TW S2T CS mapping, *variables*), `正確的那樣` → `正確的那一個` (typo, *the right solution*), `而是隻有正式騎士` → `而是只有正式騎士` (S2T artifact `只` → `隻`, *only a Formal Knight*), `區域性的肌肉力量` → `局部的肌肉力量` (automated S2T conversion bug, *localized muscle strength*). Added term `整勁` (*Unified Force*).
- Chapter 34 repairs: `更復雜` → `更複雜` (S2T homograph artifact `复` → `復` instead of `複`, *more complex*), `將右手向前退出` → `將右手向前推出` (homophone typo `退` → `推`, *thrust his right hand forward*), `兩者時間應該是存在一定差距的` → `兩者之間應該是存在一定差距的` (homophone typo `時間` → `之間`, *a gap between the two*), `便宜不多` → `偏移不多` (homophone typo `便宜` → `偏移`, *hadn't missed by much*). Added terms `出劍訓練` (*Sword-Thrusting Training*), `格布` (*Gridded Cloth*), and `訓練劍` (*Training Sword*).
- Chapter 35 repairs: `沒有在報座標` → `沒有再報座標` (homophone typo `在` → `再`, *stopped calling out coordinates*), `從來也聽說過` → `從來沒聽說過` (typo `也` → `沒`, *never heard of*), `實打實的出現了` → `實打實地出現了` (`的` → `地`), `收到了莫里斯的一點點特殊對待` → `受到了莫里斯的一點點特殊對待` (homophone typo `收` → `受`, *received a touch of special attention*), `查了至少六七個格子` → `差了至少六七個格子` (homophone typo `查` → `差`, *off by at least six or seven squares*), `連續刺激` → `連續刺擊` (typo `刺激` → `刺擊`, *repeated thrusts*), `身體之外東西` → `身體之外的東西` (missing `的`), `聽到羅恩冷汗直冒` → `聽得羅恩冷汗直冒` (typo `到` → `得`, *cold sweat broke out on Ron's back*), `練出來這份熟練度` → `練出來的這份熟練度` (missing `的`). No new named characters, locations, or spells introduced.
- Chapter 36 repairs: `打出不錯的成就` → `打出不錯的成績` (typo `成就` → `成績`, *score respectable marks*), `迴圈往復` → `循環往復` (automated S2T CS mapping `循环` → `迴圈`, *in a repeating cycle*), `報到名字的隊伍` → `報出/點到名字的隊伍` (typo `到` → `出` / `報` → `點`, *every squad whose name is called*). Added terms `超凡煉體術` (*Transcendent Body-Refining Art*), `通用合力定律` (*Universal Law of Unified Force*), `完美先行版` (*Perfect Advance Edition*), and `軍需官` (*Quartermaster*).
- Chapter 37 repairs: `楞了幾秒` → `愣了幾秒` (*froze solid for several seconds*), `隨機就是一陣惡寒` → `隨即就是一陣惡寒` (homophone typo `隨機` → `隨即`, *followed immediately by a chill*), `這話一齣` → `這話一出` (automated S2T homograph bug `出` → `齣`, *the moment those words left his mouth*), `沉甸甸的時候` → `沉甸甸的石頭` (typo `時候` → `石頭`, *a heavy stone pressing down*), `這可真實到底體現在什麼地方呢` → `這個真實到底體現在什麼地方呢` (typo `可` → `個`, *where does that reality actually show itself?*), `有一個意外出現了` → `又一個意外出現了` (homophone typo `有` → `又`, *the next incident*). Added location `Blackstone Outpost` (`黑石崗哨`), rank `首席軍法官` (*Chief Military Judge*), and updated `Waynes` (`韋恩斯`) and `副統領` entries.
- Chapter 38 repairs: `避免自己也別淘汰` → `避免自己也被淘汰` (homophone typo `別` → `被`, *avoid getting eliminated himself*), `檢視` → `查看` (automated S2T artifact, *inspect*), `強壯鎮定` → `強裝鎮定` (homophone typo `強壯` → `強裝`, *forced himself to look calm*), `說這話` → `說著話` (homophone typo `這` → `著`, *trading casual remarks*), `對中` → `隊中` (homophone typo `對` → `隊`, *middle of the column*), `都是絕對呢` → `都是絕地呢` (homophone typo `絕對` → `絕地`, *a dead zone / death trap*), `是不是我亂陣型了` → `是不是我打亂/弄亂陣型了` (missing verb, *Did I mess up the formation?*), `開啟存放畸變獸角的盒子` → `打開存放畸變獸角的盒子` (automated S2T conversion artifact for `打开`, *opened the box*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `聯絡在一起` → `聯繫在一起` (S2T artifact `联系` → `聯絡`, *tied to*). No new named characters, locations, or spells introduced.
- Chapter 39 repairs: `再次基礎上` → `在此基礎上` (homophone typo `次` → `此`, *on top of that*), `但絕對騙過他自己` → `但絕對騙不過他自己` (missing `不`, *could never fool himself*), `更多隻求` → `更多只求` (S2T artifact `隻` → `只`, *only sought*), `窮這獨善其身` → `窮則獨善其身` (typo `這` → `則`, Mencius proverb), `南段` → `南端` (typo `段` → `端`, *southern edge*), `教官本質` → `教官本職` (homophone typo `本質` → `本職`, *an instructor's job*), `空伐其身` (classical variant/typo of `空乏其身` in Mencius quote). No new named characters, locations, or spells introduced.
- Chapter 40 repairs: `對映到現實世界` → `映射到現實世界` (automated S2T CS mapping `映射` → `對映`, *projected onto the real world*), `不敢那這個問題去請教莫里斯` → `不敢拿這個問題去請教莫里斯` (homophone typo `那` → `拿`, *didn't dare bring that question to Morris*), `非常強烈預感` → `非常強烈的預感` (missing `的`), `大機率` → `大概率` (automated S2T artifact, *almost certainly*). Added character `Laurie` (`勞瑞`), squad `Ninth Squad` (`第九小隊`), and term `世界真實` (*World's Reality*); expanded `Blackstone Outpost` notes.
- Chapter 41 repairs: `考驗的眾人` → `考驗的是眾人` (missing `是`, *testing how everyone performed*), `檢視` → `查看` (automated S2T artifact, *peering/checking*), `有原生樹木組成的柵欄` → `由原生樹木組成的柵欄` (homophone typo `有` → `由`, *a palisade of living trees*), `訊息` → `消息` (automated S2T artifact, *warning/news*), `資訊` → `信息` (automated S2T artifact, *reports/information*), `那麼那麼` → duplicated `那麼`, `做為瞭望組` → `作為瞭望組` (variant `做為` → `作為`, *as a lookout team*), `世界真是` → `世界真實` (homophone typo, *World's Reality*), `深處秩序當中` → `身處秩序當中` (homophone typo, *inside an order*), `而這是` → `而這時` (homophone typo, *by then*), `當時是毫不猶豫地` → `當然是毫不猶豫地` (typo `當時` → `當然`, *didn't hesitate*), `不斷迴圈` → `不斷循環` (automated S2T CS mapping `循环` → `迴圈`, *cycling repeatedly*), `一邊倒的碾壓` → `一邊倒地碾壓` (`的` → `地`), `實際` → `實際上` (missing `上`), `儘快` → `盡快` (TW variant, *right now*). No new named characters, locations, or spells introduced; Laurie's sex remains unspecified.
- Chapter 42 repairs: `哪怕區域儘管也有` (garbled phrasing in raw L5, *even though wolves had battered that section too*), `習慣秩序意外` → `習慣秩序以外` (homophone typo `意外` → `以外`, *besides being accustomed to order*), `隨機高呼` → `隨即高呼` (homophone typo `隨機` → `隨即`, *immediately raised his voice*), `被狼群激進` → `被狼群擠進` (homophone typo `激進` → `擠進`, *wolves squeezing through the gate*), `面對的人或者` → `面對的是人或者` (missing `是`), `大興生物` → `大型生物` (typo `興` → `型`, *large creatures*), `賈斯汀` → `賈斯廷` (character name variant for *Justin*), `作為像是一柄尖刀` → redundant `作為`, `什麼其他什麼劍勢動作` → duplicated `什麼`, `各自選擇的一個方向` → `各自選擇了一個方向` (`的` → `了`), `儘可能` → `盡可能` (TW variant), `從未想過到的程度` → `從未想過的程度` (redundant `到`), `六隻流動小隊` → `六支流動小隊` (measure word typo `隻` → `支`), `兩三百隻` / `幾百只` (S2T inconsistency on `隻`), `來來回衝殺` → `來來回回衝殺` (missing `回`). Added character `Milo` (`米洛`, male) and term `骨哨` (*Bone Whistle*); Laurie's sex remains unspecified.
- Chapter 43 repairs: `排除了迪米` → `派出了迪米` (typo `除` → `出`, *contributed/sent Dimi*), `訊息` → `消息` (automated S2T artifact, *news/word*), `確實對普通人` → `卻是對普通人` (homophone typo `確實` → `卻是`, *yet for ordinary folk*), `彙報` → `匯報` (variant, *report*). No new named characters, locations, or spells introduced; Laurie's sex remains unspecified.
- Chapter 44 repairs: `分別出` → `分辨出` (typo `別` → `辨`, *tell/judge*), `大機率` → `大概率` (automated S2T artifact, *almost certainly*), `直至靜默地等待著` → `只是靜默地等待著` (typo `直至` → `只是`, *just waited in silence*), `手持武器計程車兵` → `手持武器的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *armed soldiers*), `浸溼` → `浸濕` (*blood-soaked*), `著實不想一般孩子` → `著實不像一般孩子` (typo `不想` → `不像`, *hardly like ordinary children*), `相通的地面` → `相同的地面` (homophone typo `相通` → `相同`, *the same ground*), `不弱與他` → `不弱於他` (homophone typo `與` → `於`, *no weaker than his own*), `也就罷了了` → `也就罷了` (duplicated `了`), `儘量` → `盡量` (TW variant), `就在羅恩面前安撫好` → `就在羅恩勉強安撫好` (IME `mianqiang` → `mianqian` typo `面前` → `勉強`, *just as Ron barely managed to steady*), `一隻小隊` → `一支小隊` (measure word typo `隻` → `支`, *a squad*), `永遠不會好結果` → `永遠不會有好結果` (missing `有`, *never ends well*). No new named characters, locations, or spells introduced; Laurie's sex remains unspecified.
- Chapter 45 repairs: `一隻標槍` → `一支標槍` (measure word typo `隻` → `支`, *a javelin*), `一刀兩段` → `一刀兩斷` (homophone typo `段` → `斷`, *cleave in two*), `完成超出想像` → `完全超出想象` (typo `完成` → `完全` and TW variant `想像` → `想象`, *completely beyond imagination*), `對方四隻撞擊在劍身上` → `對方四指撞擊在劍身上` (homophone typo `四隻` → `四指`, *four fingers*), `提出的那一腳` → `踢出的那一腳` (homophone typo `提` → `踢`, *the kick he had just thrown*), `兩隻劍` → `兩支劍` (measure word typo `隻` → `支`, *two swords*), `喝到` → `喝道` (homophone typo `到` → `道`, *barked*), `滑稽了一步` → `滑稽的一幕` (typo, *an absurd, comical sight*), `捱打` → `挨打` (variant, *taking a beating*), `主要是那裡老人在對峙` → `主要是那些老人在對峙` (typo `那裡` → `那些`, *mainly those elderly figures*), `迴圈往復` → `循環往復` (automated S2T CS mapping `循环` → `迴圈`, *in a repeating cycle*), `極限到底哪兒` → `極限到底在哪兒` (missing `在`, *where this creature's limit lay*), `泛著金屬光澤的胸口` → `泛著金屬光澤的胸骨` (word-slip `胸口` → `胸骨`, *ribcage/sternum*), `肉頭上的肉芽` → `骨頭/傷口上的肉芽` (typo `肉頭`, *along the torn edges of the wound*). Added `Seventh Squad` (`第七小隊`); Laurie did not appear and remains unspecified.
- Chapter 46 repairs: `訊號` → `信號` (automated S2T artifact for *signal*), `更像是再拿棍子捅人` → `更像是在拿棍子捅人` (homophone typo `再` → `在`, *poking someone with sticks*), `侷限性` → `局限性` (TW variant, *limitations*), `不要再最後幾步鬧出笑話來` → `不要在最後幾步鬧出笑話來` (homophone typo `再` → `在`, *don't make fools of ourselves in the final few steps*), `羅恩獲取可以拿起這柄劍` → `羅恩或許可以拿起這柄劍` (homophone typo `獲取` → `或許`, *might have managed to pick it up*), `保留編製` → `保留編制` (TW variant, *kept their rosters*). Added terms `荒民` (*Wastelander*) and `超凡武器` (*Transcendent Weapon*). Laurie spoke briefly with no gender cues; sex remains unspecified.
- Chapter 47 repairs: stray comma in `安心呢！，至少也要`; `去外看看外面的世界` → `去外邊/出去看看外面的世界` (missing word/extra `外`); `看中` → `看重` (homophone typo, *how highly they valued Morris*); `訊息` (2×) → `消息` (automated S2T artifact for *news/word/report*); `反應` → `反映` (homophone typo, *reflect/show up first in*); `此時在看場上還在於荒民小孩戰鬥的羅恩` → `此時再看場上還在與荒民小孩戰鬥的羅恩` (homophone typos `在` → `再`, `於` → `與`); `儘可能` → `盡可能` (TW variant); `瞭解` → `了解` (TW variant). Added characters `Brandon` (`布蘭登`, male) and `Marin` (`瑪林`, male), guild `Malin Merchant Guild` (`麥林商會`), and terms `秩序之力` (*Power of Order*) and `聽勁` (*Listening to Force*). Laurie did not appear; sex remains unspecified.
- Chapter 48 repairs: `物件` → `對象` (Taiwanese S2T mapping artifact for `对象`, *victim/target*); `相當對的現代特點` → `相當多的現代特點` (typo `對` → `多`, *quite a few modern traits*); `大機率` → `大概率` (automated S2T artifact, *almost certainly*); `很難在退回去了` → `很難再退回去了` (homophone typo `在` → `再`, *hard to slip back*); `資訊` → `信息` (automated S2T artifact, *information*); `舒了一口` → `舒了一口氣` (missing `氣`, *let out a quiet breath of relief*); `血液迴圈` → `血液循環` (automated S2T CS mapping `循环` → `迴圈`, *blood circulation*). Added term `超凡自愈` (*Transcendent Self-Healing*). Laurie did not appear; sex remains unspecified.
- Chapter 49 repairs: `當崗哨前的其餘六支隊伍卻並沒有結束` → `但崗哨前的其餘六支隊伍卻並沒有結束` (typo `當` → `但`, *yet the other six squads out front weren't done*); `比較危機` → `比較危急` (homophone typo, *dire/precarious*); `反覆切割` → `反復切割` (TW variant, *repeated cuts*); `磨鍊` → `磨練` (variant, *trial*); `幻象` (2×) → `幻想` (homophone typo, *idealized/imagined*); `看著對著遠處對峙的雙方` → `看著遠處對峙的雙方` (extra `對著`); `努力地衝記憶中找出` → `努力地從記憶中找出` (homophone typo `衝` → `從`, *racked his memory*); `資訊` (2×) → `信息` (automated S2T artifact, *information*); `瞭解` → `了解` (TW variant). Added character `Charles` (`查爾斯`, captain of the Twelfth Squad, sex unspecified), squad `Twelfth Squad` (`第十二小隊`), and terms `原始巫術` (*Primitive Witchcraft*), `負能量` (*Negative Energy*), `黑魔法` (*Black Magic*), `邪術` (*Evil Sorcery*), and `文明之敵` (*Enemies of Civilization*); expanded `荒民` entry. Laurie did not appear; sex remains unspecified.
- Chapter 50 repairs: `想像` → `想象` (TW variant); `檯面` → `台面` (TW variant, *underhanded plots*); `曆史` → `歷史` (automated S2T homograph bug `历` → `曆`, *history*); `這很違反自覺` → `這很違反直覺` (homophone typo `自覺` → `直覺`, *flew in the face of all intuition*); `具備表現為強烈的反社會性` → `卻表現為強烈的反社會性` (garbled duplication from previous line); `地球上` → harmonized to `Blue Star` (author slip, echoing Ch. 23); `如果莫里斯所的都是真的` → `如果莫里斯所說的都是真的` (missing `說`); `揹負` → `背負` (TW variant, *carry guilt*); `那些荒民如果應付其他敵人呢` → `那些荒民如何應付其他敵人呢` (typo `如果` → `如何`, *how do they deal with*); `大機率` → `大概率` (automated S2T artifact, *good chance*). Added terms `秩序之源` (*Source of Order*) and `混亂陣營` (*Chaos Faction*). Neither Laurie nor Charles appeared; both remain unspecified.
- Chapter 51 repairs: `傳了拉出來` → `傳了出來` (extra `拉`, *echoed out*); `資訊` → `信息` (automated S2T artifact, *information/messages*); `快速一邊交流一邊快速移動著` (duplicated `快速`); `距離莫名變成的情況` → `距離莫名變長的情況` (typo `變成` → `變長`, *distances stretching inexplicably*); `訊號` (2×) → `信號` (automated S2T artifact, *signal*); `各隊都投射的標槍` → `各隊都投射了標槍` (typo `的` → `了`); `天氣天幕` → `黑氣天幕` (typo, *canopy of black mist*); `連線起來` → `連接起來` (TW S2T CS mapping `连接` → `連線`, *linked up with*). Added terms `傳承儀式` (*Inheritance Ritual*) and `混亂之域` (*Domain of Chaos*). Neither Laurie nor Charles appeared; both remain unspecified.
- Chapter 52 repairs: `羅恩准備` → `羅恩準備` (variant `准` → `準`); `傳遞訊號` → `傳遞信號` (automated S2T artifact, *signal*); `訊息` → `消息` (automated S2T artifact, *news/word*); `地球上的事` → harmonized to `Blue Star` (author slip, echoing Ch. 23 & Ch. 50); `寄託與別人的理性` → `寄託於別人的理性` (homophone typo `與` → `於`). No new named characters, locations, factions, or magic terms introduced. Neither Laurie nor Charles appeared; both remain unspecified.
- Chapter 53 repairs: `大機率` → `大概率` (automated S2T artifact, *almost certainly*); `瞭解` → `了解` (TW variant); `時刻再變` → `時刻在變` (homophone typo `再` → `在`, *shifting from moment to moment*); `函式` (2×) → `函數` (TW S2T artifact, *function*); `這不過這倒和` → `只不過這倒和` (extra `這`, *though that did line up with*); `半個小時候` → `半個小時後` (homophone typo `候` → `後`, *after nearly half an hour*); `等著通紅的雙眼` → `瞪著通紅的雙眼` (homophone typo `等` → `瞪`, *staring with bloodshot eyes*); `四個人模糊人影` → `四個模糊人影` (extra `人`, *four blurry human silhouettes*). No new named characters, locations, factions, or magic terms introduced. Neither Laurie nor Charles appeared; both remain unspecified.
- Chapter 54 repairs: `不然他稍微回覆理智` → `這才讓他稍微恢復理智` (typo `不然` → `這才` and variant `回覆` → `恢復`, *pulled him back to his senses*); `至於普通人相當` → `只與普通人相當` (typo `至於` → `只與`, *no stronger than ordinary mortals*); `更準確地說法` → `更準確的說法` (`地` → `的`, *to put it more accurately*); `這道這番結合現實的鼓舞話語` → `聽到這番結合現實的鼓舞話語` (typo `這道` → `聽到`, *hearing those stirring words*). Added character `Sivara` (`席瓦拉`, sex unspecified). Neither Laurie nor Charles appeared; both remain unspecified.
- Chapter 55 repairs: `沒有可以壓低聲音` → `沒有刻意壓低聲音` (homophone typo `可以` → `刻意`, *hadn't deliberately lowered their voices*); `瞭解` → `了解` (TW variant); `表情` → `表現` (typo in Arnold's announcement, *performance*); `宣佈` → `宣布` (variant); `回覆清明` → `恢復清明` (variant/homophone typo, *cleared*); `按照哨塔牆腳` → `按在哨塔牆腳` (typo, *pinned firmly against the base of the watchtower wall*); `抓住羅恩的隔壁` → `抓住羅恩的胳膊` (typo `隔壁` → `胳膊`, *gripped Ron's arm*); `僅次與` → `僅次於` (homophone typo `與` → `於`, *second only to*); `資訊` (3×) → `信息` (automated S2T artifact, *message/information*); `訊號` (3×) → `信號` (automated S2T artifact, *signal*); `南方發現**` (authorial placeholder for the unfamiliar whistle syllable Ron hadn't learned yet, rendered contextually as *something unidentified*); `有一里作用` → `有一里左右` (typo `作用` → `左右`, *around half a kilometer out*, paired with Dimi's *less than five hundred meters*); `那是最好戰鬥準備的手勢` → `那是做好戰鬥準備的手勢` (typo `最好` → `做好`, *hand signal to prepare for combat*). Added terms `隔音結界` (*Soundproofing Barrier*) and `傳音入密` (*Voice Transmission*). Laurie, Charles, and Sivara did not appear; all remain unspecified.
- Chapter 56 repairs: `訊號` (3×) → `信號` (automated S2T artifact, *signal*); `宣佈` → `宣布` (variant, *announced*); `意識到自己說了` → `意識到自己說漏了/說多了` (missing word, *realized he had let too much slip*); `羅恩還像再問` → `羅恩還想再問` (homophone typo `像` → `想`, *wanted to press for more*); `莫里斯也其他教官的催促下` → `莫里斯也在其他教官的催促下` (missing `在`, *urged on by the other instructors*); `浸溼` → `浸濕` (*drenched*); `社群` → `社區` (automated S2T artifact for `社区`, *neighborhoods*); `一隊巡邏計程車兵` → `一隊巡邏的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *a squad of patrolling soldiers*); `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `嬌羞不一` → `嬌羞不已` (typo `不一` → `不已`, *blushed crimson*); `不瞭解` → `不了解` (TW variant). Added terms `邪教徒` (*Cultist*), `守備部隊` (*Garrison Troops*), `文書` (*Official Document*), and `巫師` (*Wizard*). Laurie, Charles, and Sivara did not appear; all remain unspecified.
- Chapter 57 repairs: `瑪麗大嬸` (5×) → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `才決定將領地選擇王國邊陲` → missing `在` (*chose to place his territory on the kingdom's frontier*); `忙迴響` → `忙回想` (homophone/S2T typo, *hurriedly racked his memory*); `瞭解` → `了解` (TW variant); `還是隻能` / `當然這是隻按照` → `還是只能` / `當然這是只按照` (S2T artifact `隻` → `只`). Added character `First Lord of Sis` (`初代領主`, male), fallen kingdom `Kingdom of Gustala` (`古斯塔拉王國`), and terms `大騎士` (*Great Knight*), `巫師遺寶` (*Wizard Relic*), `巫師遺物` (*Wizard Artifact*), `赫琉斯秩序` (*Order of Helius*), and `東方血統` (*Eastern lineage*). Laurie, Charles, and Sivara did not appear; all remain unspecified.
- Chapter 58 repairs: `視窗期` / `視窗` (title + 2× body) → `窗口期` / `窗口` (automated S2T artifact, *promotion/advancement window*, NOT computer window); `齊同並進` → harmonized as *advanced in lockstep*; `接著呼吸法` → `藉著呼吸法` (homophone typo, *through a breathing method*); `更只要要怎麼做` → `更知道要怎麼做` (typo, *knew what he had to do*); `以後一種都用` → `以後一直都用` (typo, *for the rest of his life* / *always*); `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); Qidian plea tag `【求推薦】` stripped from heading. Added terms `超凡強化` (*Transcendent Enhancement*), `強化等級` (*Enhancement Tier*), and `待整理程式` (*Programs Pending Organization*). Note: `程式` / `秘紋程式` / `待整理程式` / `第一人稱視角` / `第三人稱視角` are genuine programmer/gaming metaphors. Laurie, Charles, and Sivara did not appear; all remain unspecified.
- Chapter 59 repairs: `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `莫名奇妙` → `莫名其妙` (typo, *inexplicably*); `儘早` → `盡早` (TW variant); `這也他能夠成為主教的最大資歷` → missing `是` (`這也是他能夠成為主教的最大資歷`); `他同意扯下身上的長袍` → homophone typo `同意` → `同樣` (*likewise / also tore off his robe*); `阿納塔西` → typo for `阿塔納西` (*Athanasi*); `最多隻能` → `最多只能` (S2T artifact `隻` → `只`). Added characters `Ionel` (`伊奧內爾`, male), `Nasar` (`納薩爾`, male), and `Athanasi` (`阿塔納西`, sex unspecified); locations/factions `Empire of Oz` (`奧茲帝國`), `Church of World Salvation` (`救世教`), and `Land of Divine Punishment` (`神罰之地`); and terms `啟明星` (*Morning Star*), `神諭任務` (*Oracle Mission*), `救贖之神` (*God of Redemption*), `祭司` (*Priest*), `神罰` (*Divine Punishment*), and `心靈權杖` (*Scepter of the Mind*). Laurie, Charles, and Sivara did not appear; all remain unspecified alongside Athanasi.
- Chapter 60 repairs: `自作主張為其實` → extra `為` (*taking matters into his own hands*); `阿納塔西` → typo for `阿塔納西` (*Athanasi*); `還這是快啊` → typo `這` → `真` (*they really are fast*); `深處偽神之國邊界` → homophone typo `深處` → `身處` (*living/sitting along the border of this nation of false gods*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`); `想像` → `想象` (TW variant); Qidian plea tag `【求推薦】` stripped from heading. Added location `Ruins of the Forsaken` (`棄絕者遺蹟`), updated `Church of World Salvation` (`救世教` / `救世教會`) notes (forbids disguises; 7 knights left: 2 High-Rank, 5 Mid-Rank), updated `Athanasi` (`阿塔納西`) to Male (`he/him`, confirmed by `他` in raw Ch. 60 L59), noted `救贖之主` (*Lord of Redemption*) under `God of Redemption`, and added terms `偽神之國` (*Nation of False Gods*), `救贖使者` (*Envoy of Redemption*), and `救贖正道` (*True Path of Redemption*). Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 61 repairs: `連線縫隙處` → `連接縫隙處` (TW S2T CS mapping `连接` → `連線`, *joints and seams*); `收到訊息後` / `傳回過訊息` / `帶來了一個訊息` → `消息` (automated S2T artifact for *news/word/report*); `反而一會兒還有得發` → `反正一會兒還有得發` (typo `反而` → `反正`, *anyway*); `開啟另外一隻一飲而盡` → `打開另外一支一飲而盡` (automated S2T artifact for `打开` + measure word `隻` → `支` for vial); `今天聖靈教在東境策劃了四五起大規模獻祭` → `今年` (typo `天` → `年`, echoing Ch. 13's `明天`→`明年`, *this year*); `即便即便是扭曲的金幣` → duplicated `即便` (*even warped gold coins*). Added character `Garrick` (`加里克`, male), location `Gnarlwood Outpost` (`虯木崗哨`, with `虯木森林` / *Gnarlwood Forest* and `虯木哨塔` / *Gnarlwood Watchtower*), cults `Holy Spirit Cult` (`聖靈教`) and `Order of Supreme Virtue` (`至善騎士團`), and term `信鴉` (*Messenger Raven*). Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 62 repairs: `就像便戲法一樣` → `就像變戲法一樣` (homophone typo `便` → `變`, *like a magic trick*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`); `開啟鎧甲面罩` → `打開鎧甲面罩` (automated S2T artifact for `打开`, *flipped open his visor*); `經驗豐富計程車兵` → `經驗豐富的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *experienced soldiers*); `位置資訊` (2×) / `同步資訊` → `信息` (automated S2T artifact, *location coordinates / relaying coordinates*); `估算資料` → `估算數據` (TW S2T artifact for `数据`, *rough estimate*); `相較於其他敵人要更加纖細一些` → `地方` (typo `敵人` → `地方`, *compared to timber elsewhere*); `大力支援` → `大力支持` (automated S2T artifact, *back wholeheartedly*; contrast with `支援高階騎士` in L97, which is genuine `支援` / *send High-Rank Knight reinforcements*); `不過是是為了` → duplicated `是`; `透露的訊息` → `消息` (automated S2T artifact, *information*); `有可能在這時候說話` → `說謊` (typo `說話` → `說謊`, *lied*, confirmed by the next clause); minor Simplified leak `几瓶` → `幾瓶`. Added character `Meredi` (`梅瑞迪`, sex unspecified) and updated `Marin` (`瑪林`, now appears directly). Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 63 repairs: `並不遠` → `並不願` (typo, *might not want to see*); `言辭拒絕` → `嚴詞拒絕` (typo, *flatly refused*); `也很在諸多不同的聲音` → `也存在諸多不同的聲音` (typo, *plenty of dissenting voices*); `報以同情` → `抱以同情` (homophone typo, *viewed with sympathy*); `古斯塔夫` (3×, author slip for *Gustav*) → harmonized to `古斯塔拉` (*Kingdom of Gustala*); `記憶中` → `記憶著` (typo, *memorizing*); `強大隻是其次` → `強大只是其次` (S2T artifact `隻` → `只`); `中階騎士` / `初階騎士` → harmonized to `Mid-Rank Knight` / `Junior Knight`; `資訊` → `信息` (automated S2T artifact, *every detail on the battlefield*); `才有能` → `才有可能` (missing `可`); `一直龐然大物` → `一隻龐然大物` (homophone typo `直` → `隻`, *a colossal creature*); `這隻有九首怪物` → `這隻九首怪物` (extra `有`). Added terms `大陸六國` (*Six Nations of the Continent*), `荒民王子之亂` (*Wastelander Prince Rebellion*), and `東境大開拓` (*Great Eastern Expansion*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 64 repairs: `氣力將近` → `氣力將盡` (homophone typo, *whose momentum was nearly spent*); `已經纏上劍身毒蛇` → missing `的` (*the viper already coiled around his blade*); `心臟陡然加快了波動` → `搏動` (homophone typo, *heartbeat spiked violently*); `遊斗` → `遊鬥` (Simplified leak `斗` → `鬥`, *circling and skirmishing*); `反覆` → `反復` (TW variant); `表面溼噠噠也不是口水` → `濕噠噠的也不是口水` (missing `的` + TW variant `溼`); `我們這隻隊伍` → `我們這支隊伍` (measure word typo `隻` → `支`, *our squad*); `隊友臉色或擔憂或緊張的表情` → `臉上` (typo `臉色` → `臉上`, *expressions on his teammates' faces*); `實際他的意識` → `實際上他的意識` (missing `上`); `這樣變化` → `這樣的變化` (missing `的`); `心心念唸` → `心心念念` (TW variant/typo). Added terms `戰鬥形態` (*Combat Form*) and `超凡感知` (*Transcendent Perception* / `超凡直覺` *Transcendent Intuition*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 65 repairs: `多少大了` → `有多大了` (typo, *how heavy the pressure was*); `或者提莫里斯擋一下` → `替莫里斯` (homophone typo `提` → `替`, *block an attack for Morris*); `這種情況下發生` → `這種情況發生` (extra `下`, *let that happen*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`); `親睞於淨肉` → `青睞於淨肉` (typo `親` → `青`, *favored Purified Meat*); `發訊號` → `發信號` (automated S2T artifact `讯号` → `信號`, *send the signal*); `如法徹底斬殺` → `無法徹底斬殺` (typo `如` → `無`, *couldn't finish it off cleanly*); `領隊衛隊的戰陣中` → `領地衛隊的戰陣中` (homophone typo `隊` → `地`, *Territory Guard's Battle Formation*). Added terms `淨肉` (*Purified Meat*) and `蛻變獸` (*Metamorphosed Beast*). Meredi appeared with no gender cues; Laurie, Charles, and Sivara did not appear; all four remain unspecified.
- Chapter 66 repairs: `一隻小隊` → `一支小隊` (measure word typo `隻` → `支`, *a single squad*); `可那隻要狂吃猛塞` → `可那只要狂吃猛塞` (S2T artifact `隻` → `只`); `一箇中階騎士` → `一個中級騎士` (variant `箇` → `個` + harmonized `中級騎士` / *Mid-Rank Knight*); `成就高階的訊息` → `消息` (automated S2T artifact, *word/news of his breakthrough*); `向領主大人提建設的話` → `提建議` (typo `建設` → `建議`, *offered advice/suggestions to His Lordship*, confirmed by `而不是建議` and `答應他的建議`); Qidian plea tag `【求推薦、求追讀】` stripped from heading. Added character `Pence` (`彭斯`, male). Meredi, Laurie, Charles, and Sivara did not appear; all four remain unspecified.
- Chapter 67 repairs: `你們怎麼讓他變異到戰鬥形態了` → `它` (pronoun typo referring to the Aberrant Beast); `更多隻提供了視野作用` → `更多只提供了視野作用` (S2T artifact `隻` → `只`); `畸變獸的訊息` / `傳回訊息說` → `消息` (automated S2T artifact, *word/reports*); `那種多話的嘴` → `那張多話的嘴` (typo, *his big mouth*); `鄉下領地吧` → `嘛` (particle typo, *just a backwater territory*); `阿納塔西` → `阿塔納西` (*Athanasi*, recurring typo); `窺探見到` → `窺見到` (redundant word); `能奧茲帝國` → missing `從` (*from the Empire of Oz*); `赫琉斯動靜` → `赫琉斯東境` (IME/homophone slip, *eastern border of Helius*); `的最大地盤` → `的最大底牌` (garbled homophone typo, *his greatest trump card*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`). Added terms `棄絕者` (*the Forsaken*), `棄絕者遺物` (*Relics of the Forsaken*), `棄絕者後裔` (*Descendant of the Forsaken*), `荒野之友` (*Friend of the Wild*), and `寂靜護符` (*Amulet of Silence*). Meredi, Laurie, Charles, and Sivara did not appear; all four remain unspecified.
- Chapter 68 repairs: `邪教徒的訊息` → `消息` (automated S2T artifact, *word/reports of cultists*); `資訊` (16×) → `信息` (automated S2T artifact, *information/details*); `瞭解` → `了解` (TW variant); `毫無遺漏地出現這個意識重構的小世界中` → missing `在` (`出現在`); `感官資訊所組成卻出現了分層` → missing noun/phrase (`所組成的畫面`); `片區域卻出現了一個感知空洞` → missing `那` (`那片區域`, *that patch*); `哪怕區域` (4×, L87, L93, L95, L97) → `那片區域` (recurring typo, *that patch*); `極大機率` → `極大概率` (automated S2T artifact, *very high chance*); Qidian plea tag `【求推薦、求追讀】` stripped from heading. No new named characters, locations, factions, or formal spells/ranks introduced. Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 69 repairs: `固定在要後側的標槍` → `腰後側` (homophone typo `要` → `腰`, *strapped behind his waist*); `就是毫無察覺地` → `就會毫無察覺地` (typo `是` → `會`); `一個就不在不久前剛剛獲得超凡感知的高階騎士` → extra `不在` (`就在不久前`, *not long ago*); `那隻標槍` → `那支標槍` (measure word typo `隻` → `支`, *that javelin*); `阿納塔西` (5×, recurring typo) → `阿塔納西` (*Athanasi*); `許可權` → `權限` (Taiwan S2T artifact, *authority*); `也不顧上剛剛死的同伴` → `也顧不上` (typo, *couldn't spare another thought for his fallen comrade*); `訓練小隊` → `巡邏小隊` (IME slip `xunlian` → `xunluo`, *patrol squad*). Added Church of World Salvation ranks `執事` (*Deacon*) and `聖劍執事` (*Deacon of the Sacred Sword*), and updated `Athanasi` (`阿塔納西`). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 70 repairs: `檢視` (2×) → `查看` (automated S2T artifact, *inspect/check*); `沒有來的感覺` → `沒由來的感覺` (typo, *unprovoked/sudden feeling*); `訊息` → `消息` (automated S2T artifact, *word/report*); `相識一眼` → `相視一眼` (homophone typo, *exchanged a glance*); `讓我們和你一去吧` → `一起去吧` (missing `起`, *go with you*); `敵情訊號` → `信號` (automated S2T artifact, *enemy-contact signal*); `推導後面大概二十步左右` → `退到後面` (homophone typo `推導` → `退到`, *pulled back roughly twenty paces*); `往前幾乎步` → `幾步` (typo, *a few steps forward*); `四個五人影` → `四五個` (typo, *four or five human silhouettes*); `途徑距離較近的枝椏` → `途經` (homophone typo, *close to its path*); `高聳纏綿` → `纏繞` (typo/slip, *high and tangled*). No new named characters, locations, factions, spells, or ranks introduced. Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 71 repairs: `闢火蛛絲布` / `闢火` (title + 6× body) → `辟火蛛絲布` / `辟火` (automated S2T conversion artifact, *Fire-Warding Spidersilk Cloth*); `拉昇` → `拉升` (TW variant, *surged to a peak*); `一個的扭曲` → `一個扭曲` (extra `的`); `一推再推` → `一退再退` (homophone typo, *forced back again and again*); `再次在於那一齣` → `再次遭遇那一出` (typo + S2T `齣` → `出`, *running into that same trap again*); `訊號` → `信號` (automated S2T artifact, *signal*); `許可權` → `權限` (Taiwan S2T artifact, *command authority*); `彙報` → `匯報` (TW variant, *report*); `懷疑地目光` → `懷疑的目光` (`地` → `的`); `不甚誤中` → `不慎誤中` (homophone typo, *inadvertently tripped*); `反覆` → `反復` (TW variant); `極細金色` → `極細金絲` / `金線` (missing noun, *ultra-fine gold thread*); `隻能` → `只能` (S2T artifact); `製作成衣是` → `製作成衣時` (homophone typo `是` → `時`, *when tailoring*); `之所知道` → `之所以知道` (missing `以`); `訊息` → `消息` (automated S2T artifact, *news/information*); `舍不捨得` → `捨不捨得` (variant). Harmonized `救世會` to `Church of World Salvation` (`救世教` / `救世教會`). Added terms `辟火蛛絲布` (*Fire-Warding Spidersilk Cloth*) and `金幣卡槽` (*Gold-Coin Slot*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 72 repairs: `闢火蛛絲布` → `辟火蛛絲布` (automated S2T conversion artifact, *Fire-Warding Spidersilk Cloth*); `已經陸續明顯裂縫的` → smoothed as *lined with spreading, unmistakable cracks*; `避免自身收到傷害` → `受到傷害` (homophone typo `收` → `受`, *suffering harm*); `迴歸` → `回歸` (TW variant); `反應了` → `反映了` (homophone typo `反應` → `反映`, *reflected*); `按找羅恩的觀察` → `按照羅恩的觀察` (typo `找` → `照`, *by Ron's observations*); `那麼他們一點也就只能8點經驗` → `一天` (typo `點` → `天`, *only 8 XP a day*); `也並影響` → `也並不影響` (missing `不`, *didn't ruin/affect*). Harmonized `救世會` (2×) to `Church of World Salvation`. No new named characters, locations, factions, spells, or ranks introduced. Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 73 repairs: `捉襟現肘` → `捉襟見肘` (homophone typo, *stretched thin*); `反覆` → `反復` (TW variant); `儘可能` → `盡可能` (TW variant); `資料` (4×) / `資料分析` / `資料面板` → `數據` / `數據分析` / `數據面板` (Taiwan S2T artifact for `数据`, *data*); `帶入騎士狀態` / `帶入「羅恩」軀體` / `非帶入騎士狀態` → `代入` (homophone typo `帶入` → `代入`, *entering/immersing into*); `騎士基本` → `騎士級別` (homophone typo, *Formal Knight level*); `資訊` → `信息` (automated S2T artifact, *information*); `視覺化` (2×) → `可視化` (TW S2T artifact for `可视化`, *visual/visualize*); `切實反應` → `切實反映` (homophone typo `反應` → `反映`, *accurately reflect*); `剛剛作對了沒有` → `做對了沒有` (typo `作` → `做`, *got it right*); `也就說` → `也就是說` (missing `是`, *in other words*); `像汙染秘紋一樣載體身軀看到呢` → missing `被` (`被載體身軀看到呢`, *seen by his vessel's body*). Added Attribute Panel metrics `呼吸法同步進度` (*Breathing Method Sync Progress*), `肉身強化進度` (*Physical Enhancement Progress*), and `身體合力進度` (*Unified Body Force Progress*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 74 repairs: `過往資料` → `過往數據` (Taiwan S2T artifact for `数据`, *past data*); `指標不治本` → `治標不治本` (homophone typo, *treats the symptoms without curing the root*); `反應著` → `反映著` (homophone typo `反應` → `反映`, *reflects*); `持續研究者` → `持續研究著` (homophone typo `者` → `著`, *kept researching*); `被他放在豎放在左手邊的長劍` → `被他豎放在左手邊的長劍` (duplicated `放在`, *propped upright beside his left side*); `瑪麗大嬸` (3×) → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `日次訓練` → `日常訓練` (typo `次` → `常`, *routine drills*); `瞭解` → `了解` (TW variant); `也先可以加入` → `也可以先加入` (transposed word order, *or join in the meantime*); `釋出避難的通知` → `發布避難的通知` (TW S2T artifact for `发布`, *issued an evacuation notice*); `儘量` → `盡量` (TW variant); `又這樣的領民` → `有這樣的領民` (homophone typo `又` → `有`, *with townsfolk like these*). Added term `騎士中隊` (*Knight Squadron*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 75 repairs: `突然想起` → `突然響起` (homophone typo, *suddenly rang out*); `釋出` (2×) → `發布` (TW S2T artifact for `发布`, *issued*); `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `儘量` (2×) → `盡量` (TW variant); `這時目前` → `這是目前` (homophone typo `時` → `是`, *that was currently*); `佇列` → `隊列` (Taiwan S2T artifact for `队列`, *orderly lines*); `放下吧` → `放心吧` (typo, *don't worry*); `會和` → `會合` (homophone typo, *link up*); `訊息` → `消息` (automated S2T artifact, *news/message*); `非常塊` → `非常快` (homophone typo `塊` → `快`, *very soon/fast*); `機率較小` → `概率較小` (automated S2T artifact, *slim chance*). Added character `Lupp` (`盧普`, male). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 76 repairs: `隨機問道` → `隨即問道` (homophone typo `隨機` → `隨即`, *paused mid-step / promptly asked*); `看你看來` → `在你看來` (typo `看` → `在`, *to your eyes / felt to you*); `說道這裡` → `說到這裡` (homophone typo `道` → `到`, *paused on purpose*); `初階騎士` / `中階騎士` (6×) → harmonized to `Junior Knight` (`初級騎士`) / `Mid-Rank Knight` (`中級騎士`); `普通選擇的一條路` → `普遍選擇的一條路` (typo `普通` → `普遍`, *the road the vast majority of people walk*); `至於如果培養血脈` → `至於如何培養血脈` (typo `如果` → `如何`, *how to cultivate a bloodline*); `最多隻能` → `最多只能` (S2T artifact `隻` → `只`, *barely chill*). Added terms `血脈異能` (*Bloodline Ability*), `超凡血脈` (*Transcendent Bloodline*), `新晉騎士` (*Newly Promoted Knight*), `血繼儀式` (*Bloodline Inheritance Ritual*), `二次破限` (*Second Limit-Break*), and `極寒異能` (*Extreme-Cold Ability*). Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 77 repairs: `教員` → `教官` (variant/slip for *instructor*); `食物保險` → `食物保鮮` (typo `保險` → `保鮮`, *food preservation*, matching `保鮮` in the preceding line); Simplified leak `几乎` → `幾乎`; `一般意義是天賦的界限` → `一般意義上天賦的界限` (typo `是` → `上`, *what people normally mean by talent*); `還未自己發現了羅恩` → `還為自己發現了羅恩` (homophone typo `未` → `為`, *felt quietly smug over discovering Ron*); `會和` (2×) → `會合` (homophone typo `和` → `合`, *rejoin*); `資訊` (2×) → `信息` (automated S2T artifact, *details/information*); `想來到最壞的那種情況` → `想來到了最壞的那種情況` (missing `了`, *if things truly came to the worst*); `下了一跳` → `嚇了一跳` (homophone typo `下` → `嚇`, *gave everyone a fierce jolt*); `即時攔住了對方` → `及時攔住了對方` (homophone typo `即時` → `及時`, *intercepted them in time*). No new named characters, locations, factions, or magic terms introduced. Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 78 repairs: `黎明瞭` (2×) → `黎明了` (automated S2T artifact, *dawn broke*); `這一齣` → `這一出` (automated S2T homograph bug `出` → `齣`, *a twist like this*); `支援` → `支持` (automated S2T artifact, *backed/supported*); `做這時` → `做這事` (typo `時` → `事`, *moving at once*); `在執行` → `再執行` (homophone typo `在` → `再`, *act while relaying*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`); `侷限性` → `局限性` (TW variant, *limits*); `機率` → `概率` (automated S2T artifact, *odds*); `準備事物` → `準備食物` (typo `事` → `食`, *prepare food*); `阿納塔西` (2×, lines 99 and 101) → `阿塔納西` (*Athanasi*, recurring typo); harmonized `救世會` to `Church of World Salvation`; Qidian plea tag `【求推薦、求追讀】` stripped from heading. No new named characters, locations, factions, spells, or ranks introduced. Meredi, Laurie, Charles, and Sivara did not appear and remain unspecified.
- Chapter 79 repairs: `明白髮生了什麼` → `明白發生了什麼` (automated S2T homograph bug `发` → `髮`, *knew what had happened*); `大聲喝到` → `大聲喝道` (homophone typo `到` → `道`, *shouted*); `安排事物` → `安排食物` (typo `事` → `食`, *arranged food*, echoing Ch. 78); `彙報` → `匯報` (TW variant, *report*); `唸誦` → `念誦` (TW variant, *recite*). Added character `Severn` (`塞汶`, male — previously unnamed castle steward in Ch. 78) and terms `王國敕令` (*Royal Edict*), `光輝之主` (*Lord of Radiance*), `正神` (*True God*), and `神聖箴言` (*Sacred Maxim*). Updated `Laurie` (`勞瑞`) to Male (`he/him`, confirmed by `但他很快就想通了...於是他立刻將這個辦法通知了出去` in raw Ch. 79 L83). Meredi, Charles, and Sivara did not appear and remain unspecified.
- Chapter 80 repairs: `瞭解` → `了解` (TW variant); `牴觸` → `抵觸` (TW variant, *aversion*); `是有誰` → `是由誰` (homophone typo, *who decides*); `唸誦` / `唸道` / `唸完` / `唸了` / `唸叨` → `念誦` / `念道` / `念完` / `念了` / `念叨` (TW variant, *recite/mutter*); `許可權` → `權限` (Taiwan S2T artifact, *authority*); `複雜檢查` → `負責檢查` (typo `複雜` → `負責`, *responsible for checking*); `給予瞭解答` → `給予了解答` (automated S2T homograph bug `了` → `瞭`, *answered*); Qidian plea tag `【求推薦、求追讀】` stripped from heading. Added character `Dennis` (`丹尼斯`, sex unspecified) and term `光輝箴言` (*Radiant Maxim*); updated `王國敕令`, `光輝之主`, and `神聖箴言` entries. Meredi, Charles, and Sivara did not appear and remain unspecified.
- Chapter 81 repairs: `自習檢視` → `仔細查看` (typo `自習` → `仔細` + S2T artifact `檢視` → `查看`, *carefully inspect*); `唸誦` (2×) → `念誦` (TW variant, *recite*); `附近沒有處在黑暗中的房間外` → `附近沒人、處在黑暗中的房間外` (typo `沒有` → `沒人`, *a darkened room with no one else nearby*); `過幾年就有能長出一茬` → `過幾年就能長出一茬` (extra `有`, *another crop grows back in a few years*); `道路和彷彿` → `道路和房屋` (typo `彷彿` → `房屋`, *roads and houses*, corroborated by Ch. 82's order for townsfolk to rebuild homes); `訊息` → `消息` (automated S2T artifact, *word/news*); `中階騎士` → harmonized to `Mid-Rank Knight` (`中級騎士`); `福斯領主` → `西斯領主` (verified author slip in final line for *Lord of Sis*, NOT a separate *Lord Foss*—`福斯` is his second son Young Master Foss fighting outside, also referenced in Ch. 90 `福斯的關注`); harmonized `救世會` (3×) to `Church of World Salvation`. Added term `秩序儀式` (*Order Ritual*). Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 82 repairs: `意識到到東邊` → `意識到東邊` (duplicated `到`); `訊息` (5×) → `消息` (automated S2T artifact, *news/word*); `迴盪` → `回蕩` (TW variant, *echoed*); `儘快` → `盡快` (TW variant, *as quickly as possible*); `更多隻是` → `更多只是` (S2T artifact `隻` → `只`); `瑪麗大嬸` (2×) / `瑪麗嬸嬸` → harmonized to `Aunt Mary`; `放下吧` → `放心吧` (typo, *don't worry*); `檢視` → `查看` (automated S2T artifact, *check out*); `計程車兵` (3×) → `的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *soldier(s)*); stray ASCII colon in `又問:`. No new named characters, locations, factions, spells, or ranks introduced. Dennis appeared with no gender cues; Meredi, Charles, and Sivara did not appear; all four remain unspecified.
- Chapter 83 repairs: `訊息` (2×, title + body) → `消息` (automated S2T artifact, *news/word*); `沒有受傷計程車兵` → `沒有受傷的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *uninjured soldiers*); `只將目光聚集活著的人身上` → missing `在` (*kept his gaze fixed on the living*); `但在訓練走了一圈後` → `訓練場` (missing `場`, *after circling the training ground*); `正向找人詢問一下` → `正想找人詢問一下` (homophone typo `向` → `想`); `在及時擊殺` → `再及時擊殺` (homophone typo `在` → `再`); `就是再想` → `就是在想` (homophone typo `再` → `在`); `中階` → harmonized to `Mid-Rank Knights` (`中級騎士`); `瞭解` → `了解` (TW variant). No new named characters, locations, factions, spells, or ranks introduced; updated `Morris` (has a young daughter) and `Territory Guard` (a little over two hundred Formal Knights). Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 84 repairs: `瞭解` (2×) → `了解` (TW variant); `對地方的熟悉程度` → `對敵方的熟悉程度` (homophone typo `地方` → `敵方`, *familiarity with the enemy*); `想像` → `想象` (TW variant); `拉昇` → `拉升` (TW variant, *spiked to a peak*); `莫名啟蒙` → `莫名其妙` (typo, *inexplicably*); `資訊` → `信息` (automated S2T artifact, *information*); `聯絡起來` → `聯繫起來` (TW S2T artifact, *connect/link*); `訊息` → `消息` (automated S2T artifact, *news/information*); `對於光輝之主名號` → missing `的` (*the Lord of Radiance's name*); harmonized `救世會` (3×) to `Church of World Salvation`. Added term `邪神祭司` (*Evil-God Priest*); updated `Empire of Oz` (northwest of Helius; continent's strongest nation) and `Church of World Salvation` (absolute mortal enemy of Helius). No new named characters or locations introduced. Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 85 repairs: `資訊` (2×) → `信息` (automated S2T artifact, *information/details*); `訊息` → `消息` (automated S2T artifact, *news/word*); `那就能能夠` → `那就能夠` (duplicated `能夠`); `侷限` → `局限` (TW variant); `瞭然` → `了然` (TW variant). No new named characters, locations, factions, spells, or ranks introduced; updated `劍勢` (*Sword Stance*) entry with Fifth and Ninth Sword Stance notes. Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 86 repairs: `蹦飛` → `崩飛` (homophone typo, *stone chips flying off*); `當前，這是在滿足` → `當然，這是在滿足` (typo `當前` → `當然`, *of course*); `這話一齣` → `這話一出` (automated S2T homograph bug `出` → `齣`, *at those words*); `想像` → `想象` (TW variant); `儘量` → `盡量` (TW variant); `搞得鬼` → `搞的鬼` (typo `得` → `的`, *behind it*); `懷疑過是可能是` → `懷疑過可能是` (redundant `是`); `不僅僅研究` → `不僅僅是研究` (missing `是`); `初階騎士` / `中階騎士` (3×) → harmonized to `Junior Knight` (`初級騎士`) / `Mid-Rank Knight` (`中級騎士`). Added term `學者發瘋事件` (*Mad Scholar Incidents*). No new named characters or locations introduced (unnamed Sis Territory blacksmith referenced). Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 87 repairs: `大機率` → `大概率` (automated S2T artifact, *almost certainly*); `瑪麗大嬸` → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); Simplified leak `相比于` → `相比於` (*compared to*); `喊叫聲出` → `喊叫聲處` (homophone typo `出` → `處`, *the spot where the shout came from*); `感到的時候` → `趕到的時候` (homophone typo `感` → `趕`, *by the time he arrived*); `已經為了四五個人` → `已經圍了四五個人` (homophone typo `為` → `圍`, *four or five men had already crowded around*); `被終於開啟` → `終於被打開` (word-order slip + S2T artifact `開啟` → `打開`, *was finally cut open*); `翻到的可能` → `翻倒的可能` (homophone typo `到` → `倒`, *chance of tipping over*). Added characters `Mata` (`瑪塔`, male) and `Bulin` (`布林`, male). Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 88 repairs: `大機率` → `大概率` (automated S2T artifact, *almost certainly*); `地球上` / `地球宇宙` (3×, author slip echoing Ch. 23, 50, 52) → harmonized to `Blue Star`; `區域性` → `局部` (automated S2T conversion artifact, *localized*); `也不是隻有人體` → `也不是只有人體` (S2T artifact `隻` → `只`); `藉助` → `借助` (TW variant); `腦海中突然出了導師的這句話` → missing verb `浮現` (*surfaced abruptly in his mind*); `儘快` → `盡快` (TW variant); `汙染秘紋的在這片區域` → extra `的`; `被木梁壓在下面計程車兵` → `被木梁壓在下面的士兵` (classic `69shuba.tw` `計程車` splitting `的士` bug for *the soldier pinned beneath a wooden beam*); `廢墟里面` → `廢墟裡面` (Simplified leak); `訊號` (2×) → `信號` (automated S2T artifact, *signal*); `楞了一下` → `愣了一下` (*blinked*). Added character `Gerard` (`傑拉爾`, sex unspecified). Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 89 repairs: `儘快` → `盡快` (TW variant, *as soon as possible*); `在地球上的時候` → harmonized to `Blue Star` (author slip); `在這麼個操蛋的時間` → `世界` (IME `sj` typo echoing Ch. 28, *in a world this wretched*); `瞭解` (2×) → `了解` (TW variant); `瑪麗大嬸` (3×) → harmonized to `Aunt Mary` (`瑪麗嬸嬸`); `第一次進入訓練時` → `第一次進入訓練場時` (missing `場`, echoing Ch. 83, *the first time he had entered the training ground*). Added character `Andre` (`安德烈`, male — Jason's squad captain, confirmed by `他小隊` in raw L17). Gerard, Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 90 repairs: `走羅恩面前` → `走到羅恩面前` (missing `到`, *stepped up to Ron*); `應下了調整` → `應下了挑戰` (homophone typo, *accepted the challenge*); `地球上` / `地球` (2×, author slip echoing Ch. 23, 50, 52, 88, 89) → harmonized to `Blue Star`; `無論往那個方向` → `哪個方向` (typo, *in any direction*); `隨意新增` → `添加` (TW S2T artifact, *add extra seasonings*); `彙報` → `匯報` (TW variant, *report*); `訊息` (2×) → `消息` (automated S2T artifact, *news/word*); `是福斯少爺` → missing comma (`是，福斯少爺`); `瞭解` → `了解` (TW variant); `靠著椅背上` → `靠在椅背上` (grammar slip, *leaning back against his chair*); `紋案` → `紋樣` / *decorative motifs*; `儘快` → `盡快` (TW variant, *as soon as possible*); Qidian plea tag `【求推薦、求追讀】` stripped from heading. No new named characters, locations, factions, spells, or ranks introduced. Gerard, Meredi, Charles, Sivara, and Dennis did not appear and remain unspecified.
- Chapter 91 repairs: `你的導致突襲失敗` → interpreted as `你的行為導致突襲失敗` (missing/garbled `行為`, *your actions caused the raid to fail*). Added character `Fidi` (`菲迪`, male; a High-Rank Knight of the Church of World Salvation; `他` in the raw text confirms he/him).
- Chapter 92 repairs: `修剪` → `修建` (author typo, *road construction*); `通用一些列` → `通過一系列` (homophone/word-choice typo, *through a series of*); plea tag `【求推薦、求追讀】` stripped from the heading. Added characters `Jochi` (`喬奇`, male; this year's apprentice instructor) and `Narl` (`納爾`, sex unspecified; Territory Guard soldier and Jochi's younger brother).
- Chapter 93 repairs: `上期` → `上次` (typo, *the previous time*); `更多隻是` → `更多只是` (S2T homograph artifact); `汙染秘紋衝軀體中` → interpreted as `汙染秘紋從軀體中` (homophone typo `衝` → `從`, *Pollution Patterns from his body*); plea tag removed from heading. Added Attribute Panel terms `精神合力進度` (*Mental Unified Force Progress*), `血脈開化` (*Bloodline Awakening*), and `汙染秘紋總量` (*Total Pollution Patterns*).
- Chapter 94 repairs: `八九會在他前面進階騎士` → interpreted as `八九成會在他前面進階騎士` (missing `成`, *roughly an 80–90% chance of advancing before him*); stripped the platform plea tag from the heading. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 96 repairs: `卻追蹤目標是人體` → interpreted as `如果追蹤目標是人體` (garbled transition, *if the tracking target is a human*); `反應` used in the sense of reporting to Waynes, rendered as *report*. Added location `Radiant Church` (`光輝教堂`), planned for communal recitation of the Radiant Maxim.
- Chapter 97 repairs: `在納爾的引薦下來` → interpreted as `在納爾的引薦下` (extra `來`); `知道現在` → `直到現在` (homophone typo, *only now*); `方面領民` → `方便領民` (homophone typo, *make it easier for residents*); `使箴言的效力其中` → `使箴言的效力集中` (garbled phrase, *concentrate the Maxim's power*); `最重要的事` → `最重要的是` (homophone typo, *the most important thing was*). Added character `Fedd` (`費德`, male), terms `戰馬` (*Warhorse*) and `騎行戰鬥的戰陣` (*Mounted Battle Formation*).
- Chapter 98 repairs: `古拉塔斯` → harmonized to `Gustala` (`古斯塔拉` in the glossary; author typo in `古拉塔斯故地`). Added character `Monte` (`蒙特`, sex unspecified; Mid-Rank Knight and patrol captain), locations `East Training Ground` (`鎮東訓練場`), `Southeast Garrison` (`東南衛所`), and `Southwest Garrison` (`西南衛所`), and term `Patrol Squad` (`巡邏隊`).
- Chapter 99 repairs: `感覺並不什麼` → interpreted as `感情並不深` (garbled phrase, *they were not particularly close*); `打發` → `打法` (author typo, *combat approach*). Added terms `邪神法器` (*Evil-God Artifact*) and `惑心異能` (*Mind-Bewitching Ability*). No new characters or sex reveals.
- Chapter 100 repairs: `計程車兵` → `的士兵` (classic `69shuba.tw` `計程車` split artifact, *the soldier*); `古拉塔斯` → harmonized to `Gustala` (`古斯塔拉` in the glossary; author spelling variation). Added characters `Nina` (`妮娜`, female; Morris's wife) and `Jenny` (`珍妮`, female; Morris's daughter), location `Sis Territory Public Cemetery` (`西斯領墓園`), and terms `石堆` (*Stone Cairn*), `卓越的戰士` (*A Distinguished Warrior*), and `忠誠的戰士` (*A Faithful Warrior*).
- Chapter 101 repairs: `計程車兵` → `的士兵` (classic `69shuba.tw` split artifact, *one of his companions*); `買櫝還珠` rendered as an idiom tooltip (*buying the box and returning the pearl*). Added character `Old George` (`老喬治`, male), caretaker of the West Training Ground storeroom.
- Chapter 102 repairs: `熱寂` rendered as *heat death*, the final equilibrium in which no usable energy remains; preserved the yin-yang reference in the chapter title and added a literal-CN tooltip in the prose. No new characters, locations, factions, spells, ranks, or recurring terms introduced.

- Chapter 103 repairs: interpreted the reference to the Territory Guard arriving in Meredi's account consistently with the Territory Guard as an organization; translated 戰陣 consistently as *Battle Formation*. Meredi's sex is confirmed male (他 appears repeatedly in the raw chapter). No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 105 repairs: removed the duplicated `來` in `如果僅以維持訓練來來算` (*if counting only what was needed to maintain training*); rendered the paired `可能` in the Pollution Pattern / knightly-system relationship as a single uncertainty in natural English. Added recurring term `準生命能量` (*Quasi-Life Energy*), the virtual state that can convert into Life Energy when the body has sufficient nutrients. No new characters or sex reveals.

- Chapter 106 repairs: `猶豫昨天` → `由於昨天` (homophone typo, *since yesterday*); `新引力` → `吸引力` (homophone typo, *attraction*); `善良` → interpreted as `閃亮` (author typo, *bright*, matching the light-filter comparison); `外出帶領的風險` → interpreted as `外出帶來的風險` (typo, *risks of venturing outside*). Added event term `比武大會` (*Martial Tournament*). No new named characters or sex reveals.
- Chapter 107 repairs: 那不禁能夠 → 那不僅能夠 (corrected typo, *could not only purify*); removed extra 是 in 但就在是在這種情況下; removed duplicated 無法 and 因為. Added concept 另類淨化儀式 (*Unusual Purification Ritual*), Ron's observation of the Lord's apparent ability to remove Pollution Patterns from subjects and objects. No new characters or sex reveals.

- Chapter 108 repairs: 民眾計程車氣 → interpreted as 民眾的士氣 (classic 69shuba.tw 計程車 split artifact, *residents' morale*); 有些的人才 rendered as *talented people*; removed the duplicated 比 in 個人比比武; corrected 來於自寒冰呼吸法 to 來自於寒冰呼吸法 (*derived from the Frost Breathing Method*). Added terms 血脈秘法 (*Bloodline Technique*) and 冰冷之觸 (*Cold Touch*). No new characters or sex reveals.
- Chapter 109 repairs: `搭載桌邊` → interpreted as `搭在桌邊` (author typo, *rested his hand on the edge of the desk*); `坐椅` rendered as *chair*; `楞了一下` → `愣了一下` (homophone typo, *blinked*). Revealed the Lord of Sis's personal name, Praegus (普雷格斯); no new characters or sex reveals. Added terms `血脈沸騰` (*Bloodline Surges*), `血脈弊病` (*Bloodline Disorder*), and `盛夏之戰` (*Mid-Summer War*).
- Chapter 110 repairs: no source repairs were needed; translated the leave notice directly. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 111 repairs: `羅恩他` → removed extra `他`; `穿遇到西斯領` → interpreted as `穿越到西斯領` (*since arriving in Sis Territory*); `拍馬也趕不上` / `水磨功夫` / `天大的機緣` rendered as idiom tooltips; `學徒訓莫里斯教官` translated as training under Instructor Morris. Added character Abe (`阿貝`, male), location Garrison Camp (`戍衛營地`), and term Force-Control Sparring (`虛力對抗`). Abe is confirmed male (他 appears in the raw text).
- Chapter 112 repairs: corrected the source description of virtual and actual force; rendered slang for planted spectators with a tooltip; corrected the subject of the anxious glance and Ron moving away from Abe; rendered the final thought as first-person monologue. No new named entities; the existing Wizard Artifact entry covers the paper.
- Chapter 113 repairs: rendered `地球上的經驗` as *Blue Star* per setting terminology; translated `不可可能預見到` as *almost impossible to foresee* (removed duplicated `可能`); added literal-CN tooltip for `身體不會說謊`; idiom `一案不二審` rendered with a tooltip. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 114 repairs: all author references to `地球` rendered as `Blue Star`; translated the homesickness verse and Cartesian reference with tooltips; rendered the attribute panel as a blockquote with glossary-standard metric and technique names. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 115 repairs: rendered gamer slang `氪` with a tooltip as investing heavily in Fire-Kindling Potion; added tooltips for the *Gundam plan*, Wastelander heart-removal trope, and gaming `bug` metaphor. Used existing Attribute Panel, Body Patterns, Transcendent Patterns, and Pattern Program terms. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 116 repairs: `地球上` rendered as `Blue Star`; interpreted `研究室` as `研究時` (*while doing other research*); rendered `加點強化` with a gaming-slang tooltip. Added ability `初級透視` (*Basic Clairvoyance*), which works only when space remains continuous between Ron and the target. No new named characters or sex reveals.
- Chapter 117 repairs: `梅特隊長` harmonized to Monte (name typo); interpreted `這一起` as Ron waking/getting up; rendered `地球` as `Blue Star`; added an idiom tooltip for `十張嘴也沒法開脫` (*no amount of explaining could clear his name*). No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 118 repairs: `梅特隊長` harmonized to Monte (name typo); `吐糟` → `吐槽` (typo, *complained*); `見證性` → `見證下` (garbled phrase, *before the eyes of the crowd*); `第一論` → `第一輪` (homophone typo, *first round*); removed the stray colon after Praegus's announcement; added a literal-CN tooltip for `自己幻想的崢嶸也算` (*even imagined former glory counts*). No new named characters, locations, factions, spells, ranks, or recurring terms introduced. No sex reveals.
- Chapter 119 repairs: interpreted `反應了` as `反映了` (*reflected*); preserved Ron's programmer metaphor in *Combat Technique Program*. Added character Chris (`克里斯`, male; `他` in the raw text confirms he/him) and term `戰技程式` (*Combat Technique Program*).
- Chapter 120 repairs: interpreted `天賦不加` as `天賦不佳` (*not especially talented*); rendered `難兄難弟` and `顆粒無收` with idiom tooltips. Added character Adrian (`阿德里安`, male; the raw uses `他`).
- Chapter 121 repairs: interpreted `地球上的知見` as knowledge from Blue Star; read `以羅恩階段打聽到` as `以羅恩現階段打聽到` (*from what Ron had learned so far*); added idiom tooltips for `一差永差`, `用劍說話`, and `水到渠成`. Added character Mika (`米卡`, male; `小子` in the raw text confirms he/him).
- Chapter 122 repairs: added tooltip notes for `風頭最盛`, `走不到一塊`, `見過血`, and `速戰速決`. No source typo repairs were needed. Added character Jude (`裘德`; sex unspecified because the raw gives no gendered pronouns).
- Chapter 123 repairs: interpreted `後輩` as `後背` (*back*), removed extra `在` in `再在留在學徒組`, and corrected `可是` to `可以`; rendered idioms `速戰速決`, `萬無一失`, `如臨大敵`, `天人交戰`, `穿小鞋`, and `挑穿` with tooltips. Added Edmund (`埃德蒙`, sex unspecified) and Avrick (`阿弗裡克`, sex unspecified).




- Chapter 124 repairs: removed duplicated `如果是`; interpreted `證明對戰` as `正面對戰` (*fight head-on*), `挑戰身位` as `調整身位` (*shift position*), and `不在追求` as `不再追求`; removed the repeated `方` in `方方方面` and interpreted `對力量的力量效率` as `對力量的利用效率` (*use force more efficiently*). Rendered `山呼海嘯`, `目眩神迷`, `時光的天塹`, `用劍說話`, and `以靜制動`, plus `速戰速決` with idiom tooltips. The rhetorical question is formatted as direct monologue without a nested tooltip. Avrick is confirmed male (`他` in the raw); no new terms were introduced.
- Chapter 125 repairs: interpreted `後輩` as `後背` (*back*); interpreted `阿弗裡克的結界` as `阿弗裡克的結局` (*Avrick's outcome*) and `身體透著再也支撐不住` as his body finally giving out. Added terms `劍心通明` (*Sword Heart Clarity*) and `奕劍術` (*Strategic Swordplay*); added a tooltip for `天旋地轉`. No new characters or sex reveals.
- Chapter 126 repairs: corrected the source's 古拉塔斯 to 古斯塔拉 (Gustala) and removed duplicated 成為成為. Added idiom tooltip for `信手拈來`; clarified that Praegus, Foss, and Waynes had each used the inheritance. No new characters or sex reveals.

- Chapter 127 repairs: corrected `古拉塔斯` to `古斯塔拉` (Gustala); interpreted the crystal as ice condensed from moisture in the air on the Eternal Ice, and rendered `悸動像是過電` as an electric-like jolt. Added `永恆之冰` (*Eternal Ice*) and `傳承冰晶` (*Inheritance Ice Crystal*). No new characters or sex reveals.
- Chapter 128 repairs: interpreted `合著吧` as `合上吧` (*close it*); corrected `在其實道路` to `在騎士道路` (*along the knightly path*). Rendered `萌新` and `啃老` with literal-CN slang tooltips. Added `寒冰吐息` (*Frost Breath*), a Bloodline Technique mentioned by Jason. No new characters or sex reveals.
- Chapter 129 repairs: interpreted `一起【超凡因子】影響現實的案例` as another case of the Transcendent Factor affecting reality; added idiom tooltips for `柔情似水`, `喪心病狂`, `順其自然`, and `意猶未盡`, plus the `過電` comparison. Added `血脈改造` (*Bloodline Modification*) and `人造超凡血脈` (*Artificial Transcendent Bloodline*). No new characters or sex reveals.

- Chapter 130 repairs: Rendered 七十二變 as a folklore transformation reference with a literal-CN tooltip; kept `輸得不冤` in direct inner monologue without a nested tooltip, as required by the monologue format; preserved Ron's hypothetical reasoning about bloodline modification and advancement. No source typo or S2T repairs were needed. No new characters, locations, factions, spells, ranks, or recurring terms introduced.
- Chapter 131 repairs: Rendered `碾壓`, `將自己的小命寄託在別人手上`, `並肩作戰`, and `外柔內剛` with literal-CN tooltips. No source repairs, new characters, sex reveals, or recurring terms.
- Chapter 132 repairs: interpreted `照在其中` as `罩在其中` (Mrs. Nina's cloak covered her); rendered `師娘` with a literal-CN tooltip; interpreted `不管矜持` as setting modesty aside, and `表現也沒找到哪裡去` as not faring much better. No new characters, sex reveals, or recurring terms.

- Chapter 133 repairs: corrected 一次細密 to 一層細密 (a fine, scale-like layer); removed the duplicate 這這種; read 那邊普通長劍 as 那柄普通長劍; interpreted 超凡層面的代價 as a transcendent-level cost, rendered 用膝蓋想想也知道 as an obviousness idiom with a tooltip, and rendered cultivation-novel 煉化 as a tentative refinement metaphor. No new characters, sex reveals, locations, factions, or recurring terms.

- Chapter 134 repairs: rendered 上綱上線 with literal-CN idiom tooltips; used established Jochi, Head Instructor Arnold, Captain Monte, Bloodfire Squad, Sword Stance, Unified Force, Territory Code, and Clairvoyance terminology. No source typo repairs or sex reveals. Added recurring concept 新秩序 (*New Order*), Ron's emerging ideal of an order whose authority belongs to the system rather than individuals.

- Chapter 135 repairs: translated the author's short leave notice faithfully; no additional content inferred and no new glossary entries.
- Chapter 136 repairs: corrected `生靈教` to `聖靈教` (Holy Spirit Cult) and `阿納塔西` to `阿塔納西` (Athanasi); rendered `炮灰`, `灰溜溜地回去`, and `諱莫如深` with literal-CN tooltips. No new characters, factions, locations, or recurring terms.
- Chapter 137 repairs: corrected `阿納塔西` to `阿塔納西` (Athanasi), `差距到` to `察覺到` (noticed), `隨機` to `隨即`, and `還沒得伊奧內爾得意幾秒` to `還沒等伊奧內爾得意幾秒`; translated the restrained creatures and surviving breeding facility from context. Added the unidentified male voice in the shadow and the Transcendent Creature Breeding Chamber; added literal-CN tooltips for `不告而別`, `大張旗鼓`, `掐滅心裡的心思`, and `死磕`. No other sex reveals.
- Chapter 138 repairs: rendered `拍馬也趕不上` and `一力降十會` with idiom tooltips; kept all character references and progression metrics consistent. Interpreted `不準確繼續清剿` as `不準繼續清剿` (*stop clearing out the cultists*). No new glossary entries.
- Chapter 139 repairs: interpreted source phrase 上面還有準信 as 上面還沒準信 (no definite word yet); rendered 從他以後 as 從那以後 (from then on). Added 微動感知 (Micro-Movement Perception), 靜止感知 (Stillness Perception), and 運動感知 (Motion Perception), Ron's recurring perception-based training modes. No new characters or sex reveals.

- Chapter 140 repairs: interpreted 甚至必須要以來本體視角 from context as routine pattern analysis that does not require the true body's perspective; rendered the stated 89% and 95% Attribute Panel readings using established metrics. Added 秩序秘紋 (*Order Patterns*), the pattern system Ron compares with Pollution Patterns. No new characters or sex reveals.
- Chapter 141 repairs: corrected `方面` to `方便` (*convenient/easy to continue researching*), interpreted `慢慢的成就感` as `滿滿的成就感` (*a full sense of accomplishment*), and reconstructed `輕便的數值` as `輕便的樹枝` (*a light branch*). Rendered `跨緯度` as cross-dimensional, and added idiom/slang tooltips for `加點強化`, `小金手指`, `依依不捨`, `舉重若輕`, `一力降十會`, `愛不釋手`, and `黑科技`. Added `屬性介面視覺化` (*Attribute Panel Visualization*), `幻光` (*Illusory Light*), `減輕重量` (*Weight Reduction*), and `高頻震盪` (*High-Frequency Vibration*). No new characters or sex reveals.

```yaml
Character Name: Uncle Sam
Chinese Name: 山姆大叔
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Uncle Sam (山姆大叔)
Sect & Role: Resident of Town of Sis (Kingdom of Helius)
Aliases & Forms of Address: 
  - Called "Uncle Sam" (山姆大叔) by Ron
Relationships: Familiar local resident whom Ron greets at the Radiant Church.
Speech Style & Personality: Not yet established.
```
- Chapter 142 repairs: corrected `卓卓光輝` to `濯濯光輝` in the Radiant Maxim opening, repaired `必由原因` to `必有原因` (*there has to be a reason*), and rendered the unusual solar halo as a potentially supernatural phenomenon. Added Uncle Sam (`山姆大叔`, male; `大叔` confirms he/him).
- Chapter 143 repairs: retained the established terms *Eternal Ice*, *Fire-Kindling Potions*, *Mid-Rank Knight*, and *Inheritance Chamber*. No source typo repairs, new glossary entries, or sex reveals.
```yaml
Character Name: Theodore
Chinese Name: 西奧多
English Name (optional): 
Sex: Male (he/him)
Titles / Epithets: Bishop of the Radiant Church in Sis Territory
Sect & Role: Newly appointed Bishop of the Radiant Church in Sis Territory; resident of the eastern part of Town of Sis
Aliases & Forms of Address: 
  - Called "Theodore" (西奧多); addressed publicly as "Bishop Theodore" (西奧多主教), though he prefers simply "Theodore"
Relationships: A devout follower of the Radiant Maxim whose family home was damaged during the cultists' invasion; received the power of the Holy Light during a communal recitation.
Speech Style & Personality: Plain, humble, earnest, and compassionate; uncomfortable with formal titles and attributes all healing strictly to the will of the Lord of Radiance.
```

| 聖光之力 | Holy Light | Supernatural power granted to Theodore during a communal recitation of the Radiant Maxim; the Lord of Sis confirmed Theodore's status as one blessed by the Lord of Radiance. |
| 聖光洗禮 | Holy Light Baptism | Healing ritual performed by Bishop Theodore using the power of the Holy Light and the *Radiant Maxim* to treat ailments and old injuries. |
- Chapter 144 repairs: rendered `訊息` as news/word in context; translated the morning and evening halos as anomalies only Ron could perceive; preserved the noon Holy Light event as reported by witnesses. Added Theodore (`西奧多`, male; the raw uses `他` when referring to him) and `聖光之力` (*Holy Light*).
- Chapter 145 repairs: interpreted 更對還是仍有秘紋自行演化 as the patterns continuing to evolve on their own; rendered 削去頂上三花 as a cultivation-fiction trope with a literal-CN tooltip. Added 身體穩固程度 (Body Stability), Ron's hypothesized parameter for pattern joining, and 紋路結合鍵 (Pattern Bond), his tentative name for a connection between Transcendent and Body Patterns. No new characters or sex reveals.
- Chapter 146 repairs: interpreted `體能生命能量` as `體內生命能量` (Life Energy inside the body), and rendered the pool water as transmitting the Eternal Ice rhythm into each recipient perception. Retained established terms Body Stability, Pattern Bond, Holy Light, and Inheritance Chamber. No new glossary entries, characters, or sex reveals.

- Chapter 147 repairs: rendered 胡吃海塞 with an idiom tooltip and clarified the cultivation metaphor 逆練功法 as practicing a technique in reverse. Retained established Pattern Bond, Body Patterns, Transcendent Patterns, and Unified Body Force Progress terms. No new glossary entries or sex reveals.
- Chapter 148 repairs: interpreted 等為這一天早就做了足夠的準備 as having prepared for this day for a long time; corrected 併 to 並 in the phrase about the true body recording the sensation; rendered 資訊大爆炸 as an information explosion. Used established Life Seed, Life Energy, Unified Body Force Progress, Pattern Program, and Transcendent Power terminology. No new glossary entries, characters, or sex reveals.
- Chapter 149 repairs: interpreted `就比說` as `就比如說` (for example), `很想他` as `很像他` (much like it), and `完成由自身表意識掌控` as `完全由自身表意識掌控` (entirely controlled by the conscious mind); translated `牛馬人` as wage slaves with a slang tooltip, added a tooltip for the human-mecha analogy, and rendered `船到橋頭自然直` with an idiom tooltip. Added `智慧輔助系統` (*Intelligent Assistance System*), Ron's analogy for the Life Seed. No new characters or sex reveals.
- Chapter 150 repairs: interpreted 也就說 as 也就是說 (*in other words*), 想羅恩招招手 as 向羅恩招招手 (*beckoned Ron over*), and 我就在打磨一陣 as 我再打磨一陣 (*if only I had polished it longer*). Added idiom tooltips for `遊刃有餘`, `技窮`, and `碾壓`. Added Force Stacking (勁力疊加之法), an application of unified bodily force. No new characters or sex reveals.
- Chapter 151 repairs: harmonized `中階騎士` to `Mid-Rank Knight` (`中級騎士`); repaired `只有有過` to `只有過` (duplicated `有`), `強攻` to `搶攻` (IME homophone typo, *opened on the offensive / seized the first strike*), `收集敵方資料` / `更多資料` to `數據` (TW S2T CS mapping artifact for *data*), `如果是他的對手是一般人` to `如果他的對手是一般人` (extra `是`), `來衝個涼` to `來沖個涼` (automated S2T homograph artifact `冲` → `衝`), `默唸` to `默念` (TW variant), `不自然地窘迫` to `不自然的窘迫` (`地` → `的`), and missing `時` in `切磋使用武器的超凡能力`. Added gaming slang tooltip for `開掛` and idiom tooltip for `圓融無缺`. No new characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 152 repairs: repaired author slip `說它沒用吧，又不能用來治病` → `說它有用吧` (*call them useful, and they couldn't actually cure a disease*), paired IME slips (`xunlian`/`xunluo`, echoing Ch. 69) `夜班訓練的人` → `夜班巡邏的人` (*night-shift patrol*) and `這一塊訓練` → `這一塊巡邏` (*patrolling the stretch*), homophone typo `沒有半點差距` → `沒有半點察覺` (*not to notice a single change*), S2T artifact `最多隻是` → `最多只是`, homophone typo `召回了年輕時的感覺` → `找回了年輕時的感覺` (*brought back the feeling of being young again*), and TW variant `彙報` → `匯報` (*report*). Added idiom tooltip for `雞肋`. Added characters `Elfric` (`埃爾弗裡克`, sex unspecified) and `Walter` (`沃爾特`, sex unspecified); the child volunteer and middle-aged resident also had no gendered pronouns in the raw text.
- Chapter 153 repairs: stripped Qidian plea tag `【求訂閱！！】` from the heading; repaired S2T/typo `遠端旁人` → `遠超旁人` (*far surpassed anyone else*), homophone typo `越往重點方向` → `越往終點方向` (*the closer to the end of the trail*), TW S2T artifacts `社群` → `社區` (*neighborhood*), `檢視` → `查看` (*inspect*), `訊號` (2×) → `信號` (*signal*), TW variants `藉由` → `藉著`/`透過` (*through*), `瞭解` → `了解`, variant `宣佈` → `宣布`, and minor Simplified leak `几十米長` → `幾十米長`. Added slang tooltip for `吃瓜群眾` (*rubberneckers*). Updated `Walter` (`沃爾特`) to Male (`he/him`, confirmed by `他不由得臉色劇變` in raw L101), and confirmed the middle-aged resident is male (`他說的` in raw L7); `Elfric` remains sex unspecified. No new named characters, locations, or spells introduced.
- Chapter 154 repairs: repaired S2T artifact `大機率` → `大概率` (*almost certainly*), `社群` (2×) → `社區` (*neighborhood*), `隻用了` → `只用了` (*only took*), `訊息` → `消息` (*word/news*), TW variants `瞭解` (2×) → `了解`, `彙報` → `匯報` (*report*), homophone/word typos `領隊衛隊` → `領地衛隊` (*Territory Guard*), `瘋漲` → `瘋長` (*grow wild*), `開玩笑地語氣` → `開玩笑的語氣`, `領地開拓之處` → `領地開拓之初` (*when the territory was first being settled*), `工作區了` → `工作去了` (*headed out on patrol*), `他下去的時候` → `他下午的時候` (*that afternoon*), missing `不` in `不然也可能只用四個月` (*nor could he have*), and missing `你` in `這件事也算是參與者之一` (*you were part of this incident too*). Updated `Elfric` (`埃爾弗裡克`) to Male (`he/him`, confirmed by `他不是很確定地說道` / `在他的認知中` in raw Ch. 154) and `Monte` (`蒙特`) to Male (`he/him`, confirmed by `他下去的時候也去看過了現場` in raw Ch. 154). No new named characters, locations, factions, or spells introduced.
- Chapter 155 repairs: repaired S2T artifacts `更多隻是` → `更多只是` (*more just a way*), `好訊息` → `好消息` (*good news*), and `儲存` (3×) → `保存` (*safekeeping / record*), TW variants `彙報` → `匯報` (*report*) and `藉助` → `借助`, homophone/word typos `至於心臟都漏跳了一拍` → `以至於心臟都漏跳了一拍` (*so much so that his heart skipped a beat*), `殺生之禍` → `殺身之禍` (*a fatal disaster*), `換了一聲衣服` → `換了一身衣服` (*changed his clothes*), `詢問其中午的事來` → `詢問起中午的事來` (*asked about what had happened at noon*), and `感情這傳承冰晶` → `敢情這傳承冰晶` (*so it turns out the Inheritance Ice Crystal*). Added idiom/slang tooltips for `蹭` (*sit in on*) and `鬼使神差` (*inexplicably compelled*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 156 repairs: repaired typos `但還在最壞的情況` / `還在這樣的事` → `還好` (*fortunately*), `已經憋下去的肚子` → `已經癟下去的肚子` (*already sunken stomach*), `手指觸碰的火苗` → `觸碰到火苗` (missing `到`), `而讓他將手指放在火焰之上` → `而當他將手指放在火焰之上` (`讓` → `當`), `再次被迫開` → `再次被逼開`/`撥開` (*shoved/parted aside*), `難到` → `難道` (*could this be*), `錯過低配版的實驗` → `做過低配版的實驗` (*ran a bare-bones experiment*), and `一增再贈` → `一增再增` (*keep piling up*); repaired S2T artifact `支援` → `支持` (*support*) and TW variants `藉助` → `借助`, `儘快` → `盡快`. Added cultural/slang tooltips for `辟穀丹` (*fasting pills*), `軍糧丸` (*compressed ration pills*), and `不做人` (*ceasing to be human*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 157 repairs: repaired homophone typo `聊聊數顆星辰` → `寥寥數顆星辰` (*a sparse handful of stars*), OCR/typo `自已` → `自己` (*himself*), TW S2T artifact `社群` → `社區` (*neighborhood*), and TW variants `藉助` → `借助`, `彙報` (2×) → `匯報` (*report*), and `唸誦` → `念誦` (*recite*). Added idiom tooltips for `提心吊膽` and `信口開河`. Added term `聖光洗禮` (*Holy Light Baptism*) and updated `Theodore`'s personality/address notes. No new named characters, locations, factions, spells, ranks, or sex reveals (the unnamed church volunteer child from Ch. 152 is referred to as `男孩兒`, confirming he is a boy).
- Chapter 158 repairs: repaired TW variant `唸完` → `念完` (*finished reciting*), homophone typo `買下了好奇的種子` → `埋下了好奇的種子` (*planted a seed of curiosity*), minor Simplified leak `几句` → `幾句`, typo `很簡答` → `很簡單` (*very simple*), and variants `頒佈` → `頒布` (*issued*) and `宣佈` → `宣布` (*declaring*). Stripped `【】` around `光輝之主` (*Lord of Radiance*). Added slang tooltip for `神棍` (*charlatan*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 159 repairs: repaired S2T/OCR typo `型度的轉變` → `態度的轉變` (*change in attitude*), author typo `言辭拒絕` → `嚴詞拒絕` (*turn down flatly*, echoing Ch. 63), colloquial/typo variant `保不住` → `保不準` (*no guarantee / might well*), grammar slip `極好地勸說機會` → `極好的勸說機會`, and TW variants `剋制` → `克制`, `牴觸` → `抵觸`, `瞭解` → `了解`, `連結` → `連接`, and `唸`/`唸誦` → `念`/`念誦`. Stripped `【】` around `世界之怒` (*Wrath of the World*). Added idiom/pop-culture tooltips for `物極必反`, `人心中的成見是一座大山`, and `蹭`. Added terms `聖光啟迪` (*Holy Light Enlightenment*) and `世界之怒` (*Wrath of the World*). No new named characters, locations, factions, ranks, or sex reveals.
- Chapter 160 repairs: repaired homophone typos `深處西斯領` → `身處西斯領` (*tucked away in Sis Territory*), `送到哪裡` → `送到那裡` (*handing it off there*), and `儲存在傳承冰晶` → `保存著傳承冰晶` (*had held the Inheritance Ice Crystal*); removed duplicated `也` in `這也顯然也不大可能`; repaired S2T artifacts `訊息` → `消息` (*update/news*), `儲存` → `保存` (*holding/kept*), `社群` → `社區` (*neighborhoods*), `開啟木匣檢視` → `打開木匣查看` (*open the box to look inside*), and `變數` → `變量` (*variable*); repaired TW variants `唸叨著` → `念叨著` (*fussed*) and `反覆` → `反復` (*repeated*). Added slang tooltips for `蹭一下` (*sit in on*) and `烏龍` (*false alarm*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 161 repairs: repaired typos `仍了` → `扔了` (*toss/discard*), `一到頻率極高` → `一道頻率極高` (*a high-pitched ring*), `顯出出來的` → `顯露出來的` (*emerged/appeared*), `極寒深意` → `極寒寒意` (*bone-deep chill*), `將其一段塞到嘴裡` → `一端` (*one end*), `看的` → `看得`, `楞了幾秒` → `愣了幾秒` (*froze for a few seconds*), `這幾秒見` → `這幾秒間` (*in those few seconds*), and `在堅持至少一分鐘` → `再堅持至少一分鐘` (*hold out for at least another minute*); repaired S2T/TW artifacts `丟擲` → `拋出` (*flung out*), `訊號` → `信號` (*signal*), `公佈` → `公布` (*made public*), and `儘可能` → `盡可能`. Added idiom/slang tooltips for `如意算盤落空` (*wishful plan fell through*), `硬剛` (*forced his way past*), and `一力降十會` (*brute force beating ten kinds of skill*). No new named characters, locations, factions, spells, ranks, or sex reveals (the unnamed light-gray, weasel-like frost creature is revealed in person).
- Chapter 162 repairs: repaired IME/homophone typos `滿地爪牙` → `滿地找牙` (*knocked its teeth all over the dirt*), `那骨哨要是再睡下去` → `再吹下去` (*kept blowing that bone whistle*), and `會和` → `會合` (*rendezvous/link up*); repaired S2T/TW artifacts `大機率` (2×) → `大概率` (*most likely*), `訊號` (2×) → `信號` (*signal*), `支援` → `支持` (*support*), `資料` → `數據` (*data*), `反覆` → `反復`, and `藉助` → `借助`. Harmonized `中階騎士` to `Mid-Rank Knight` and `初階騎士` to `Junior Knight`. Added idiom/slang tooltips for `滿地找牙` (raw IME typo `滿地爪牙`), `牛皮糖` (*taffy he couldn't peel off*), `紅溫狀態` (*glowing red-hot*), `靈魂一問` (*a question straight from the soul*), and `背水一戰` (*make his last stand*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 163 repairs: repaired homophone typos `頭也不會地離開了` → `頭也不回地離開了` (*bolted without looking back*) and `做到會客室的上首` → `坐到會客室的上首` (*took the head seat of the reception room*); removed redundant `下` in `見蒙特沒有第一時間詢問超凡生物的情況下` and supplied missing verb `出發` in `就在我之前` (*just before I rode out*); repaired S2T/TW artifacts `彙報` → `匯報` (*reporting back*, title), `聯絡` → `聯繫` (*ties*), `資訊` → `信息` (*hint/information*), `唸叨著` → `念叨著` (*repeated silently*), and `儘可能` → `盡可能`. Added idiom tooltips for `前車之鑑` (*a cautionary tale*) and `走一步算一步` (*take things one step at a time*). Added character `Aidan` (`艾丹`, sex unspecified; no gendered pronouns in raw text). No new locations, factions, spells, ranks, or sex reveals.
- Chapter 164 repairs: repaired typos `手指做坐椅扶手上` → `在座椅扶手上` (*on the armrest of his chair*), `坐椅` (2×) → `座椅`, and pronoun typo `對它的持續追逐` → `對他的持續追逐` (*kept pursuing him*, referring to Ron); repaired S2T/TW artifacts `最多隻能` → `最多只能` (*at best could only*), `資訊` → `信息` (*information/details*), `瞭解` → `了解`, and Simplified leak `向往` → `嚮往` (*longed to*). Stripped `【】` around `龍嘯秘劍` (*Dragon-Roar Secret Sword*). Added idiom tooltips for `放一百個心` and `保質保量`. Added Transcendent Weapon `龍嘯秘劍` (*Dragon-Roar Secret Sword*). No new characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 165 repairs: repaired IME/homophone typos `未免太傷心了` → `未免太上心了` (*a little too invested in it*), `就好像再等` → `就好像在等` (*waiting for*), `不幸苦` → `不辛苦` (*no trouble at all*), and `這時在站起身來` → `這時才站起身來` (*only then did Foss rise*); supplied missing `的` in `拒絕了羅恩提議`; repaired S2T/TW artifacts and Simplified leak `親自制作` → `親自製作` (*condense/make it yourself*), `資訊` → `信息` (*data/information*), `溼潤` → `濕潤` (*brimmed with tears*), and `彙報` → `匯報` (*reported*). Stripped `【】` around `寒冰護體` (*Frost Body Protection*) in the title and body. Added idiom tooltips for `路不拾遺、夜不閉戶` and `人心不古`. No new characters, locations, factions, spells, ranks, or sex reveals (the unnamed subordinate reporting to Foss has no gendered pronouns in the raw text).
- Chapter 166 repairs: repaired S2T/TW artifacts `支援` → `支持` (*backed*), `資訊` (S2T of IME typo `信息`) → `信心` (*faith/confidence* in the Order of Helius), `許可權` → `權限` (*authority*), `大機率` → `大概率` (*almost certainly*), and `宣佈` → `宣布`; harmonized recurring author transposition `古拉塔斯故地` (3×) to `the former lands of Gustala` (`古斯塔拉`); repaired IME typo `王國之弦` → `王國秩序` (*the kingdom's order*, matching `王國秩序` in L45 and `伸張秩序` in L51) and typos `緊張的站著一根石柱旁邊` → `緊張地站在` (*standing nervously beside a stone pillar*). Added slang/idiom tooltips for `妥妥地` and `走個過場`. Added characters `Osric` (`奧斯里克`, male; confirmed by `他`), `Catherine` (`凱瑟琳`, female; confirmed by `公主`/`她`), and `Philip` (`菲利普`, male; confirmed by `中年男人`/`他`); faction `Knight Order` / `Senate` (`騎士團` / `元老院`); and terms `第一元老` (*First Senator*), `元老` (*Senator*), and `開拓派` (*Expansionist Faction*).
- Chapter 167 repairs: repaired typos `一直左手邊` → `一指左手邊` (*gestured toward her left*), `坐椅` → `座椅` (*chair/seat*), and `不感直視` → `不敢直視` (homophone typo, *didn't dare meet her gaze*); repaired S2T/TW artifacts `寒冰型別` → `寒冰類型` (*frost-type*), `儲存有` → `保存有` (*retained intact*), and `想像` → `想象` (*unimaginable*); harmonized `初階騎士` to `Junior Knights` (`初級騎士`). Added idiom tooltips for `受寵若驚` and `分一杯羹`. Updated `Philip` (`菲利普`) with his title *Guildmaster* (`菲利普會長`). No new characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 168 repairs: repaired S2T/TW artifacts `好訊息` → `好消息` (*good news*), `支援` → `支持` (*support*), `逕自` → `徑自` (*straight*), `瞭解` → `了解`, and `儘快` → `盡快`; repaired author typos `寄予你必要的保障` → `給予你必要的保障` (homophone typo, *grant you the necessary protections*), `你可以叫貝內迪克特，我接下來` → `你可以叫我貝內迪克特，接下來` (misplaced `我`), duplicated `打算` in `他還有打算起身迎接女兒的打算`, pronoun slip `讓女兒知道她知道` → `他知道` (*didn't want his daughter to realize he already knew*), duplicated `資源資源` → `資源`, and homophone typo `節奏` → `借走`/`接走` (*pulling Louis away*). Added idiom/slang tooltips for `套路了`, `放一百個心`, and `退一萬步說`. Added characters `Benedict` (`貝內迪克特`, sex unspecified; no gendered pronouns in raw text), `Magnus` (`馬格努斯`, male), and `Louis` (`路易`, male); added term `近衛統領` (*Commander of the Royal Guard*). No new locations, factions, or spells.
- Chapter 169 repairs: harmonized recurring author transposition `古拉塔斯` (throughout title and body) to `Gustala` (`古斯塔拉`); repaired author typos `那兩個實力` → `那兩個勢力` (*both of those factions*), `馬格努斯王國` → `馬格努斯國王` (*King Magnus*), and IME homophone typo `統治秩序之敵` → `統治秩序之地` (*ruling over a land of order*); repaired S2T/TW artifacts `支援` (2×) → `支持` (*support / sustained*), `儘早` → `盡早`, and `東巡迴來` → `東巡回來` (*return from this eastern tour*). Stripped `【】` around faction names. Added idiom tooltips for `出謀劃策`, `知女莫若父`, and `把把關`. Added factions `Gustala Swordsmanship Research Society` (`古拉塔斯劍術研究會`) and `Gustala Remnant Mutual Aid Society` (`古拉塔斯遺民互助會`), and term `領民自決` (*Domain Self-Determination*). No new named characters or sex reveals.
- Chapter 170 repairs: repaired author/homophone typos `還無反應` → `毫無反應` (*gone completely untriggered*), `瞥在一旁` → `撇在一旁` (*set aside*), `全段時間` → `前段時間` (*a while back*), `併為` → `並為` (*and to find*), `光圈就表面` → `光球表面` (*surface of the light sphere*), `可以開啟` → `刻意打開` (*deliberately left open*, also S2T `開啟` → `打開`), `高度智腦` → `高度智能` (*highly intelligent*), and missing `的` in `照在他身上月光`; repaired S2T/TW artifacts `資訊` (3×) → `信息` (*information*), `又不是隻有一個` → `又不是只有一個` (*wasn't merely*), `專案` → `項目` (*project*), and `儲存` → `保存` (*keep intact*); tightened the author's repeated phone-checking simile at the end of the sentence. Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Added idiom tooltips for `痛心疾首`, `如臨深淵`, and `度日如年`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 171 repairs: repaired homophone/word typos `差距到` → `察覺到` (*detect/notice*), `不動神色` → `不動聲色` (*keeping his expression impassive*), `找打` → `找到` (*spot/find*), `接著這股力量` → `藉著這股力量` (*riding that recoil*), and `腳步` → `腳部` (*his feet*); repaired Simplified leak `巨大沖擊` → `巨大衝擊` and S2T/TW artifacts `遮蔽` → `屏蔽` (*shutting out*), `訊號` (3×) → `信號` (*signal*), `潮溼` → `潮濕` (*damp/humid*), and `社群` (2×) → `社區` (*neighborhood*). Added idiom/simile tooltips for `鬧得沸沸揚揚`, `見好就收`, `脫一層皮`, `鐵豌豆`, and `牛皮糖`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 172 repairs: repaired homophone/word typos `依然選擇已本體形態` → `以本體形態` (*still hovered forward in its bare form*), `才進行反擊` → `來進行反擊` (*left him without enough Life Energy for another counterattack*), `去力已盡` → `氣力已盡` / `去勢已盡` (*his strength was spent*), missing `下` in `在隔著一段距離的情況`, `不知措施` → `不知所措` (*at a loss*), `給他帶來的超強的心理素質` → `帶來了` (*brought with it extraordinary composure*), missing `的` in `將斷未斷聯絡`, and indirect/pronoun slip `想和他親近一下吧` (*cozy up to me*); repaired S2T/TW artifacts `溼潤` → `濕潤` (*humid/damp*) and `聯絡` → `聯繫` (*connection*). Added idiom/slang tooltips for `寒冬臘月` (*dead of winter*), `宕機` (*crashed*), and `佛波勒` (*movie FBI showing up at the very end*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 173 repairs: repaired author/homophone typos `本地降臨` → `本體降臨` (*true body descended*), `輕柔地姿態` → `輕柔的姿態` (*drifted gently*), `差異` → `詫異` (*taken aback*), missing `與` in `似乎他預想的有些出入` (*at odds with what he had expected*), `在觀察一下` → `再觀察一下` (*watch a moment longer*), `坦露無疑` → `坦露無遺` (*laid completely bare*), `還要就我` → `還要救我` (*trying to save me*), and missing `內` in `短時間接受`; kept `支援` as genuine *reinforcements*. Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Added idiom tooltips for `不到萬不得已`, `一籌莫展`, `百思不得其解`, and `細枝末節`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 174 repairs: repaired author/IME typos `針刺版` → `針刺般` (*needle-like pain*), `心理` → `心裡` (*nerves/inside*), `然給` → `讓` (*so its eyes faced him*), `衣領出` → `衣領處` (*from inside his collar*), `尋常` → `迅速` (*quickly scooped up*), `前往` → `千萬` (*whatever you do, don't*), `誇啦` → `嘩啦` / `咔啦` (*clatter*), missing verb `感知到` in L7, extra `的` in `並無之前的用劍刺擊時`, minor `了` → `的` in `街道上傳來了`, extra `下` in `這種情況下`, and missing `只` in `夠勉強自給自足`; repaired TW S2T artifacts `設定陷阱` → `設置陷阱` (*lay traps*) and `訊號` → `信號` (*signal*). Stripped `【】` around `煉體術` (*Body-Refining Art*). Rendered title slang `果奔` as *streaking* (`裸奔`). Added idiom/slang tooltips for `一有風吹草動` (*at the slightest rustle*), `社死` (*social death*), `么蛾子` (*nasty surprises*), and `無地自容` (*wished the ground would swallow him whole*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 175 repairs: repaired author/IME typos `感覺想西邊奔行` → `趕緊向西邊奔行` (*immediately sprinted westward*), `達到自己“應該出現”在的位置` → `到達自己“應該出現”的位置` (typo `達到` + extra `在`), directional slip `邊往東走` → `邊往西走` (*hurried west*, confirmed by `西方，就在他前面` in the same sentence and `不可能再往西走` in L59), `一般捏住` → `一把捏住` (*grabbed it by the scruff*), and `直到嗎` → `知道嗎` (*Understand?!*); repaired TW S2T artifacts and variants `訊息` → `消息` (*presence/news*), `資訊` → `信息` (*message/information*), `支援` → `支持` (*support*), `彙報` → `匯報` (*reported*), and `桌球` → `台球` (*billiard ball*, Mainland usage). Harmonized `中階騎士` to `Mid-Rank Knight` (`中級騎士`), `超凡感知` to `Transcendent Perception`, and `血脈秘法` to `Bloodline Technique`. Kept the unnamed lead knight gender-neutral (no gendered pronouns in raw text). Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Added idiom/computing tooltips for `痛並快樂著` (*a painful yet exhilarating kind of thrill*), `斷點續傳` (*resumable downloads*), and `渾身上下長十張嘴巴都解釋不清` (*talk his way out even with ten mouths*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 176 repairs: repaired author/IME typos `沒有多少敵` → `沒有多少敵意` (missing `意`, *little real hostility*), `為什` → `為什麼` (missing `麼`), `忐忑心裡` → `忐忑心理` (*uneasiness*), `還不知道我為它打破原則` → `還不值得我為它打破原則` (*isn't worth me breaking my principles over*), colloquial variant `提留` → `提溜` (*lifted*), and Simplified leaks `復蘇` → `復甦` (*reviving*) and `准備` → `準備` (*went to straighten*); repaired TW S2T artifacts and variants `瞭解` (2×) → `了解`, `訊息` → `消息` (*word*), `資訊` → `信息` (*details*), and `變數` → `變量` (*complications*). Added idiom/slang tooltips for `對牛彈琴`, `滿頭問號`, `疑神疑鬼`, `欲哭無淚`, `招搖過市`, and `雞同鴨講`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 177 repairs: repaired author/IME typos `不敢輕易得知對方` → `不敢輕易得罪對方` (*didn't dare offend it carelessly*), `反覆把握` → `反復把玩` (TW variant + word slip echoing `把玩`, *handled over and over*), `又老師變得活躍了` → `又開始變得活躍了` (shifted-key/IME typo, *started getting lively again*), and `下一刻從呼吸法中領悟出來` → `下一個` (*the next person to comprehend it*); repaired TW S2T artifacts and variants `支援` → `支持` (*backing*), `頒佈` → `頒布` (*Royal Edict*), `大機率` → `大概率` (*almost certainly*), and preserved programmer terms (`硬體`, `程式`, `軟硬體不適配`). Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Harmonized `極寒異能` to `Extreme-Cold Ability`, `血脈秘法` to `Bloodline Technique`, and `傳承冰晶` to `Inheritance Ice Crystal`. Added slang/computing tooltips for `萌萌噠`, `斷點續傳`, and `真神大佬`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 178 repairs: repaired author/IME typos `對適配超凡秘紋運轉` → `最適配` (*best suited*), `人體秘紋工程組成了` → `共同組成了` (*together formed*), `勾連這` → `勾連著` (*linking together*), `這反應了` → `這反映了` (*reflected*), `實在被辦法` → `實在沒辦法` (*completely out of his hands*), `現在開來` → `現在看來` (*judging by its reaction*), `固然開始` → `果然開始` (*sure enough, started*), `沒有過度的語言` → `沒有過渡` (*zero bridge between them*), and extra `是` in `或許是他是真的沒法`; repaired TW S2T artifacts and variants `瞭解` (2×) → `了解`, `反覆` → `反復`, and TW S2T computing mappings (`執行` → `運行`, `呼叫` → `調用`, `點選` → `點擊`, alongside `快捷方式`) rendered as programmer metaphors. Stripped `【】` around `寒冰護體` (*Frost Body Protection*) and `煉體術` (*Body-Refining Art*). Added idiom tooltip for `雞同鴨講`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 179 repairs: repaired author/IME typos `報不猶豫地` → `毫不猶豫地` (*without hesitation*), `湊到近期` → `湊到近前` (*closer to inspect*), `也曾在各種神奇的血脈能力` → `也存在著` (*and that all kinds of miraculous Bloodline Abilities existed*), and missing `將` in `那暫時歸於無形的印記轉移到右手掌心`; harmonized `地球上` → `Blue Star` (author slip); repaired Simplified leak `聖光療愈` → `聖光療癒` and TW S2T artifacts/variants `開啟` → `打開` (*open up* his mindset), `迴歸` → `回歸`, `迴圈狀印記` → `循環狀印記` (*looping mark*), and `反覆` → `反復`; preserved genuine physics `質量` (*mass*). Stripped `【】` around `煉體術` (*Body-Refining Art*). Added idiom tooltip for `若即若離`. Added terms `共生印記` (*Symbiotic Mark*) and `血脈契約` (*Bloodline Contract*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 180 repairs: repaired author/IME typos `因為領地方面` → `以為領地方面` (*expected the territory would*), `告訴運動物體` → `高速運動物體` (*high-speed moving objects*), `較為眼睛的實驗` → `較為嚴謹的實驗` (*fairly rigorous testing*), `還沒有誰又這麼大的手筆` → `還沒有誰有這麼大的手筆` (*had the stomach/resources for that*), and `下降地不多` → `下降得不多`; repaired TW S2T artifacts/variants `資訊` → `信息` (*information*) and `瞭解` (2×) → `了解`; preserved genuine physics `質量` (*mass*) and `比熱容` (*specific heat capacity*). Stripped `【】` around `寒冰護體` (*Frost Body Protection*) and `剛體` (*Rigid Body*). Added idiom/cultural tooltips for `嘴硬`, `心照不宣`, `聊勝於無`, and `暗勁`. Added terms `黑暗視覺` (*Darkvision*), `剛體` (*Rigid Body*), and `類剛體狀態` (*Quasi-Rigid State*). No new named characters, locations, factions, or sex reveals.
- Chapter 181 repairs: repaired author/IME typos `必須` → `必需` (*essential for survival*), `再走了` → `在走了` (*already walking*), `心裡底氣` → `心理底氣` (*psychological reassurance*), `有計劃的增加訓練` → `有計劃地增加訓練`, `了解有些` → `了解有限` (*knew very little*), `實際` → `實際上` (*in fact*), and `說這話` → `說著話` (*as he chatted*); repaired TW S2T artifact `支不支援` → `支不支持` (*whether or not they support*); preserved genuine `支援` (*reinforce/direct support*). Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Added idiom/slang tooltips for `一知半解`, `一鱗半爪`, `心裡有鬼`, `隨遇而安`, and `蹭`. No new named characters, locations, factions, or sex reveals.
- Chapter 182 repairs: repaired author/IME typos `約定要離開` → `決定要離開` (*resolved to leave*), `掐死這一家人的熱情` → `恰似這一家人的熱情` (IME homophone `qiasi`, *just like this family's warmth*), and `提前從超凡武器來看的` → `提前送超凡武器來看的` (*delivering Transcendent Weapons ahead of schedule*); repaired TW S2T artifacts and homograph bugs `訊息` → `消息` (*news*), `資訊` (4×) → `信息` (*details/information*), `大機率` → `大概率` (*very likely*), `支援` (2×) → `支持` (*backed*), `瞭解` → `了解`, and `給予瞭解答` → `給予了解答` (S2T `了` → `瞭` before `解`). Added idiom tooltips for `旁敲側擊`, `安於現狀`, `心知肚明`, `津津有味`, `道聽途說`, and `統一思想`. Added locations/factions `Kingdom of Crete` (`克里特王國`) and `Angmar Commercial Alliance` (`安格瑪商業聯盟`), and expanded `Malin Merchant Guild` notes. No new named characters or sex reveals (the Malin Merchant Guild's Guildmaster from ~10 years ago is kept gender-neutral).
- Chapter 183 repairs: harmonized author slip `地球上` → `Blue Star`; removed duplicated `才` in `這幾個月才雖然才只進步了個位數`; repaired TW S2T artifacts `資料` → `數據` (*data/numbers*), `資訊` (2×) → `信息` (*information*), `物件` → `對象` (*ideal target to approach*), and `瞭解` → `了解`; repaired stale copy-paste Attribute Panel parenthetical slips `目前記為3級` → `目前記為4級` (matching updated `超凡等級：4級` and `生命能量：400/400`) and `每天至少增加1k` → `每天至少增加800` (matching updated `800` daily gain and raw L77's explanation). Harmonized `血脈秘法` → `Bloodline Techniques`, `血脈異能` → `Bloodline Ability`, and `中階`/`高階` → `Mid-Rank Knight`/`High-Rank Knight`. Stripped `【】` around `寒冰護體` (*Frost Body Protection*) and formatted the Attribute Panel as a `>` blockquote with bold field labels and two trailing spaces per line. Added cultural/idiom tooltips for `制空權` (*air superiority*) and `來去自如` (*come and go as they please*). Added term `類剛體秘法` (*Quasi-Rigid Body Secret Art*). No new named characters, locations, factions, or sex reveals.
- Chapter 184 repairs: repaired homophone typo `從中收益` → `從中受益` (*benefit from it*), minor grammar slip `一臉淡定的看著` → `一臉淡定地看著`, TW S2T artifacts `繫結` → `綁定` (*tied down to*) and `資訊` (3×) → `信息` (*information*), and harmonized author transposition `古拉塔斯` (2×) → `Gustala` (`古斯塔拉`); converted `兩百里` to metric (*a hundred kilometers*) consistent with Ch. 55 & 60. Added idiom tooltip for `打預防針` (*inoculating them ahead of time*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 185 repairs: repaired IME/homophone typos `高價` → `高階` (2×: `高價乃至高階之上` and `五個高價騎士`, *High-Rank*), `麥林商業` → `麥林商會` (*Malin Merchant Guild*), and `無法接觸的契約` → `無法解除的契約` (*cannot be dissolved*); repaired TW S2T artifact `區域性戰場` → `局部戰場` (*a local battlefield*) and TW variants `瞭解` → `了解`, `彙報` → `匯報`, and `想像` → `想象`. Added idiom tooltips for `財大氣粗` and `將軍難免陣前亡，更何況是小兵小卒`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 186 repairs: repaired author/IME typos `什麼都不會` → `什麼都不做` (*even when he didn't lift a finger*), `也會變得` → `也會變多` (*more chances to try*), grammar slip `變相的` → `變相地`, typo `用上心頭` → `湧上心頭` (*surged into her chest*), trailing comma slip `溝通，”` → `溝通。”`, Simplified leak `向往` → `嚮往` (*long for*), TW S2T artifacts `訊息` (2×) → `消息` (*word/news*), `支援` → `支持` (*carry/support*), `只不過這隻能` → `只不過這只能`, and TW variant `瞭解` → `了解`; harmonized author transposition `古拉塔斯` → `Gustala` (`古斯塔拉`). Added idiom/cultural tooltips for `放在袋子裡的錐子` and `世界那麼大，我想去看看`. Added term `優秀準騎士培養計劃` (*Elite Quasi-Knight Training Program*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 187 repairs: repaired author/IME typos `想要措辭` → `想好措辭` (*rack his brains over every word*), `和小隊其他加起來` → `其他[人]` (*the rest of his squad put together*), `上多了一朵小黃花` → `[頭]上` (*tucked into her hair*), `樹了一根杆子` → `豎了一根杆子` (*set up a pole*), `憑心而論` → `平心而論` (*honestly speaking*), `超農場方向走去` → `朝農場方向走去` (*toward the farm*), `走了一頓` → `走了一段` (*walked a good stretch*), `探頭探頭地` → `探頭探腦地` (*peering curiously to either side*), `實際這些` → `實際上` (*truth be told*), and `隨機便加快了腳步` → `隨即` (*quickened his stride*); repaired TW S2T artifacts `關鍵資訊` → `信息` (*something important*) and `社群中穿行` → `社區中穿行` (*cut through the residential lanes*). Added idiom/slang tooltips for `恃才傲物`, `大戰三百回合`, `蹭`, and `嘴硬`. No new named characters, locations, factions, spells, ranks, or sex reveals (the young outsider at the end is unnamed with no gendered pronouns referring to them).
- Chapter 188 repairs: repaired author/IME typos `她這次見面` → `她[知道]這次見面` (*she knew this meeting*), `做錯地的感覺` → `走錯地的感覺` (*wandered into the wrong place*), `如果沒有芬恩帶路的` → `帶路的話` (*without Finn leading the way*), `說的對` → `說得對`, `芬恩叔叔` → `芬恩[的]叔叔` (*Finn's uncle*), missing `的` in `危險與機遇參半[的]處境`, and missing `有了` in `對我們麥林商會[有了]一個較為全面的了解`; repaired TW S2T artifacts and homograph bugs `大專案` → `大項目` (*major deals*), `資訊` → `信息` (*piece of information*), `選擇籤或者不籤` → `簽` (*sign a contract*, S2T `签` → `籤`), `大機率` → `大概率` (*almost certainly*), `訊息` (2×) → `消息` (*report/news*), and TW variants `剋制` → `克制` and `瞭解` (2×) → `了解`. Added slang/allusion tooltips for `刷臉` and `白虎節堂` (*Water Margin*). Added characters `Finn` (`芬恩`, male; confirmed by `你這小子` and `他`) and `Conrad` (`康拉德`, male; confirmed by `中年男人`, `叔叔`, and `他`). No new locations, factions, spells, or ranks.
- Chapter 189 repairs: repaired author/IME typos `今天這種情況下` → `今天這種情況` (extra `下`), `實際這才是` → `實際上這才是` (*truth be told*), `感情` → `敢情` (*so it turned out*), `並不阻止抵消` → `並不能抵消` / `並不足以抵消` (*wasn't enough to offset*), `密器` → `秘器` (*secret artifacts*), `無數是` → `無論是` (*whether*), missing `是` in `其實就[是]對未知`, and homophone typo `收到限制` → `受到限制` (*restricted*); repaired TW S2T artifacts and variants `瞭解` → `了解`, `資訊` → `信息` (*information*), `大機率` → `大概率` (*very likely*), and `呼叫` → `調用` (*draw upon/requisition* resources). Stripped `【】` around `奕劍術` (*Strategic Swordplay*) and `寒冰護體` (*Frost Body Protection*). Added idiom/allusion tooltips for `後悔藥`, `太上皇`, and `樹欲靜而風不止`. Added term `王國學者` (*Kingdom Scholar*). No new named characters, locations, factions, or sex reveals.
- Chapter 190 repairs: repaired **major author name slip** `莫里斯端起茶杯` → `康拉德` (*Conrad*, since Morris died in Ch. 100); repaired typos `這麼小插曲` → `這麼[個]小插曲`, `雙方各種` → `雙方各自` (*each side*), redundant `誰` in `沒有任何人誰捨得`, and `說得大差不差` → `說的`; harmonized `中階騎士` (4×) to `Mid-Rank Knight` (`中級騎士`); repaired TW S2T artifacts and variants `大機率` → `大概率`, `只准備` → `只準備`, `儘可能` → `盡可能`, `許可權` (3×) → `權限` (*clearance*), and `物件` → `對象` (*reserved for Quasi-Knights*). Added idiom/slang tooltips for `匹夫一怒`, `傷筋動骨`, and `卡bug` (preserving Ron's programmer/gamer voice). Added terms `三級合作伙伴` (*Tier-3 Partner*) and `標準天才培養協議` (*Standard Prodigy Training Agreement*). No new named characters, locations, factions, or sex reveals.
- Chapter 191 repairs: repaired author/IME typos `毫不掩飾地態度` → `的`, `康拉德也臉色的笑容` → `康拉德臉上的笑容` (extra `也` + `色` → `上`), `忍不出揣測起來` → `忍不住揣測起來` (homophone typo), missing pronoun `我` in `你怎麼知道[我]隱藏了實力呢？`, and missing `上` in `實際[上]`; harmonized `中階騎士` (2×) to `Mid-Rank Knight` (`中級騎士`); repaired TW S2T artifact `儲存實力` → `保存實力` (*conserve strength*) and TW variants `反覆` → `反復` and `彙報` → `匯報` (*report*). Added slang/idiom tooltips for `擺爛`, `電光石火間`, and `形散而神不散`. Updated `Conrad` (`康拉德`) to note he is a High-Rank Knight (via bloodline power) and updated `高階騎士` (*High-Rank Knight*) with the revelation that they can see through everything within their sensory range. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 192 repairs: repaired author/IME typos `和騎士道路的騎士非常相似` → `和騎士道路的起始非常相似` (IME homophone `qishi`, *the beginning of the Path of Knighthood*), `遮蔽高階騎士的守護` → `感知` (*perception*), `解釋的太過詳細` → `解釋得`, `再給你解釋了一下` → `解釋一下`, `眼睛接受光線、耳朵接受音波` → `接收` (*receive*), and `要付出的多少努力呢` → `要付出多少努力呢`; harmonized `初階騎士` to `Junior Knight` (`初級騎士`); repaired TW S2T artifacts and variants `侷限` → `局限`, `未開啟` → `未打開` (*unopened*), `遮蔽` (6×) → `屏蔽` (*block/shield*), `資訊` (6×) → `信息` (*information*), `最佳化` → `優化` (*optimized*), `聯絡` → `聯繫` (*connection*), `大機率` → `大概率` (*most likely*), `超音波` → `超聲波` (*ultrasound*), and `培養物件` → `培養對象` (*trainee*). Stripped `【】` around `透視` (*Clairvoyance*). Added idiom tooltips for `殊途同歸` and `打了水漂`. Added term `超感能力` (*Extrasensory Perception*) and updated `高階騎士` (*High-Rank Knight*) with the passive-sensing and protective-intent limitation details. No new named characters, locations, factions, or sex reveals.

- Chapter 193 repairs: repaired author/IME typos `拿只筆在協議書籤一下` → `拿支筆在協議書簽一下` (measure-word/S2T `支` → `只` and S2T `签` → `籤`), `總得來算` → `總的來算` (*all things considered*), missing pronoun `羅恩` in `隨後又對[羅恩]說道`, `冷談` → `冷淡` (*aloof*), duplicated `一同` in `一同，一同交到了`, and homophone typo `手指在直面輕輕劃過` → `紙面` (*across the paper*); repaired TW S2T artifacts and variants `檢視` → `查看` (*double-check/inspect*) and `唸唸有詞` / `唸誦` → `念念有詞` / `念誦`. Added idiom/phrase tooltips for `念念有詞` and `救命底牌`. Added character `Benedic` (`本尼迪克`, male; confirmed by `讓他` / `由他來見證` / `他逐漸收斂` in raw L5/L27/L75, distinct from Princess Catherine's follower `Benedict` / `貝內迪克特`) and term `神聖之力` (*Sacred Power*). No new locations, factions, spells, or ranks.
- Chapter 194 repairs: repaired author/IME typos `架著馬車` → `駕著馬車` (homophone typo, *driving wagons*), `不併是` → `並不是` (*not that*), `活得遠比同階騎士更多的生命能量` → `獲得` (homophone typo, *generate/obtain far more Life Energy*), and `但在對手更高層次的對手時` → `但在面對更高層次的對手時` (duplicated `對手`, *when facing higher-tier opponents*); repaired TW S2T artifact `大機率` → `大概率` (*almost certainly*) and TW variant `瞭解` → `了解`. Stripped `【】` around `龍嘯秘劍` (*Dragon-Roar Secret Sword*, kept plain as a weapon), `超凡煉體術` (*Transcendent Body-Refining Art*), and `寒冰護體` (*Frost Body Protection*). Added idiom/slang tooltips for `錢多事少離家近`, `人微言輕`, and `雞肋`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 195 repairs: repaired author/IME typos `有一次提出` → `又一次提出` (*once again introduced*), missing `的` in `我們之間[的]契約`, and duplicated `這麼` in `能這麼獲得這麼明確的資訊`; repaired TW S2T artifacts and variants `資訊` → `信息` (*information*), `訊息` → `消息` (*news/word*), `許可權` → `權限` (*privileges*), `瞭解` → `了解`, `想像` → `想象`, `儘可` / `儘可能` → `盡可` / `盡可能`, and `彙報` → `匯報` (*report*). Harmonized narration to use `"Jason"` (not `"Uncle Jason"`), and kept the unnamed past scholar gender-neutral (`那位學者`). Added idiom tooltips for `洗耳恭聽`, `撕破臉皮`, and `心服口服`. Added terms `移籍費` (*Transfer Fee*), `退籍費` (*Exit Fee*), `追隨者` (*Retainer*), and `自由民` (*Freeman*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 196 repairs: repaired author/IME homophone typos `之間裡面` → `只見裡面` (*lying askew inside*), `帶上指環` → `戴上指環` (*slipped the ring onto*), `貼近中指的那一步` → `那一側`/`那一部` (*side closest to his middle finger*), `他想康拉德告辭` → `他向康拉德告辭` (*bid Conrad farewell*), `報到` slip `報道之後` → `報到之後` (*reported to headquarters*), extra `是` in `這一切的是前提是`, missing `是` in `應該不會[是]什麼開化身體的劍術了`, and stray hyphen/typo `-“這是經過嘗試實踐得出了結論。”` → `得出的結論`; repaired TW S2T artifacts `資訊` → `信息` (*signal*), `聯絡` → `聯繫` (*ties*), and `開啟` (3×) → `打開` (*open*). Harmonized `古拉塔斯` (throughout) to `Gustala` (`古斯塔拉`). Stripped `【】` around `古拉塔斯劍術研究會` (plain faction name) and `超凡煉體術` (*Transcendent Body-Refining Art*, italicized). Kept `龍嘯秘劍` (*Dragon-Roar Secret Sword*) plain as a weapon. Added idiom/slang tooltips for `如臨大敵` and `水一點`. Added terms `同心指環` (*Unison Ring*) and `封印秘匣` (*Arcane Sealing Casket*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 197 repairs: repaired author/IME homophone typos `等下你現在我這裡` → `等下你先在我這裡` (*first receive the inheritance once right here with me*) and `可以控制了身體的反應` → `刻意控制了身體的反應` (*deliberately overriding his body's reflexive flinch*), extra `是` in `如剛剛康拉德說是的`, grammar slip `後知後覺的想到` → `後知後覺地想到`, and duplicated `開始` in `開始跟隨著那小劍的頻率開始持續震盪了`; repaired TW S2T artifacts `繫結` → `綁定` (*bind*) and `產生聯絡` → `產生聯繫` (*bond/link with you*). Harmonized `古拉塔斯` (3×) to `Gustala` (`古斯塔拉`). Added tooltips for the chapter-title *World of Tanks* meme `未能擊穿裝甲` and idioms `無地自容` and `無堅不摧`. Added term `龍嘯秘劍傳承` (*Dragon-Roar Secret Sword* Inheritance). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 198 repairs: repaired author/IME typos `並沒與` → `並沒有` (*did not*), `困惑地目光` → `困惑的目光`, `全身上投入` → `全身心投入` (*threw himself wholeheartedly*), missing `能量` in `有部分生命[能量]突然憑空消失`, missing `能` in `至少還[能]回收一點材料嘛` (*at least salvage a bit of material*), and `讓他帶你取出` → `讓他帶你出去` (*have him escort you out*); repaired TW S2T artifacts and variants `流轉迴圈` → `流轉循環` (*circulation cycle*), `支援` → `支持` (*supporting*), `儘可能` → `盡可能`, `彙報` → `匯報` (*report*), `訊息` → `消息` (*news*), and `公佈` → `公布` (*announced*). Harmonized `古拉塔斯` → `Gustala` (`古斯塔拉`). Added idiom tooltips for `幾次三番`, `生生不息`, `雲裡霧裡`, and `受寵若驚`. Added term `直傷型法器` (*Direct-Damage Artifact*) and updated `龍嘯秘劍傳承` (*Dragon-Roar Secret Sword* Inheritance) with its dual-use trump-card note. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 199 repairs: repaired author typo `還未無法接受` → `還無法接受` (extra `未`, *couldn't accept yet*), missing `程度` in `高到一定[程度]後` (*pushed too high*), homophone typo `於契約本身並不匹配` → `與契約本身並不匹配` (*out of proportion with the agreement itself*), and TW variants `彙報` → `匯報` (*reporting in* in heading and body). Harmonized `古拉塔斯` → `Gustala` (`古斯塔拉`). Added idiom/slang tooltips for `在商言商`, `敗人品`, `提了個醒`, and `七嘴八舌`. Updated `Abe` (`阿貝`) with his deputy captain title, scouting role, and extraordinary perception. Added term `神聖契約` (*Sacred Contract*) noting its synced rechargeability and breach-penalty purpose. No new named characters, locations, factions, spells, or sex reveals (Aidan has no gendered pronouns in the raw text).
- Chapter 200 repairs: repaired author/IME typos `羅恩點點` → `羅恩點點頭` (missing `頭`, *Ron nodded*), `放下吧` → `放心吧` (homophone typo, *rest assured*), `交出莉雅的名字` → `叫出莉雅的名字` (homophone typo, *called out Leah's name*), missing `我` in `在我離開前告訴就行` (*just tell me before I leave*), and minor grammar slips `熱情的` → `熱情地` and `來的這麼快` → `來得這麼快`; repaired TW S2T artifacts and variants `支援` → `支持` (*supported*), `幹預` → `干預` (*interfere in*, homograph bug), `聯絡` → `聯繫` (*in contact with*), and `彙報` (4×) → `匯報` (*report*). Added idiom/slang tooltips for `好聚好散` and `蹭`. Harmonized narration to use `"Jason"` (not `"Uncle Jason"`). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 201 repairs: repaired author/IME homophone typos `想起` → `響起` (*rang out*), `他甚至在內地` → `他深知在內地` (*he knew very well that in the interior*), `暫時不去不管他` → `暫時先不管他` (*leave him alone for now*), `有哪一條` → `有那一條` (*there really is such a clause*), and missing `上` in `實際[上]也很難用到`; repaired TW S2T artifacts and variants `彙報` → `匯報` (*report*), `開啟` → `打開` (*turn back on*), `訊息` → `消息` (*word/news*), `聯絡` → `聯繫` (*in contact with*), and `檢視` → `查看` (*looked up/checked*). Harmonized `古拉塔斯` → `Gustala` (`古斯塔拉`). Stripped `【】` around `寒冰護體` (*Frost Body Protection*). Added term `王國法典` (*Kingdom Code*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 202 repairs: repaired author/IME typos `楞了一下` → `愣了一下` (*froze for a heartbeat*) and duplicated `即將即將` → `即將` (*about to*); repaired TW S2T artifacts and variants `儘快` → `盡快` (*as soon as possible*), `最多隻能` → `最多只能` (*at most*), `隻有兩個人` → `只有兩個人` (*only the two of them*), and `訊息` → `消息` (*word/news*). Added idiom tooltips for `撕破臉皮`, `興師動眾`, `成也血脈，敗也血脈`, and `造的勢`. Added term `血脈詛咒` (*Bloodline Curse*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 203 repairs: repaired author name slip `見菲利斯神情恍惚` → `菲利普` (*Philip*, consistent with the rest of the scene); repaired author typo `聽話聽得` → `這話聽得` (*hearing those words*), missing `是` in `終極目標是什麼嗎`, `實際` → `實際上`, and `過程` → `過程中`; repaired TW S2T artifacts and variants `此唸` → `此念` (*this conviction*), `聯絡` → `聯繫` (*tying that together with*), and `瞭解` → `了解`. Harmonized `救世會` to `Church of World Salvation`. Added idiom/slang tooltips for `放水` and `以和為貴`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 204 repairs: repaired author/IME homophone typos `不必赫琉斯這邊差` → `不比赫琉斯這邊差` (*no worse than Helius*), `楞了一下` → `愣了一下` (*caught off guard / paused for a heartbeat*), `規則之下形勢` → `規則之下行事` (*operate within the bounds of the rules*), `可以一旦偏離` → `可一旦偏離` (*yet the moment they strayed*), `只要所有人一直同意` → `一致同意` (*if everyone agreed unanimously*), and `想著其他領域不斷侵蝕` → `向著其他領域不斷侵蝕` (*encroaching upon every other sphere*); repaired TW S2T artifacts and variants `瞭解` (2×) → `了解`, `聯絡` → `聯繫` (*bound together*), `擴充套件` → `擴展` (*expansion*), `復仇的物件` / `被擴張的物件` → `對象` (*target*), `想像` → `想象`, and `檯面上` → `台面上`. Added idiom tooltips for `一視同仁`, `萬劫不復`, and `明碼標價`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 205 repairs: repaired author/IME typos `對這個世界的有利的` → `對這個世界是有利的` (*beneficial to the entire world*), duplicated `這` in `這這世上的事` (*affairs of this world*), homophone typo `提醒商會內部的這種趨勢` → `體現` (*show which way the wind is blowing inside the guild*), `暫時還沒有實現的話` → `暫時還沒有實現的外` (*aside from the one that hasn't come to pass yet*), homophone typo `之期我代表麥林商會` → `之前我代表麥林商會` (*earlier, when I went on the guild's behalf*), and `說到這樣的時候` → `說到這裡的時候` (*as he said it*); repaired TW S2T artifacts `大機率` → `大概率` (*almost certainly*), `學習的物件` → `對象` (*model worth studying*), and `貿易物件` → `貿易對象` (*trading partner*). Added idiom tooltips for `發光發熱`, `頑固不化`, and `全盤照抄`. Added term `秩序陣營` (*Order Faction*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 206 repairs: repaired punctuation typo `齊平。。` → `齊平。` (doubled period), missing closing quote in `“福斯少爺要見我？`, missing object `他` in `門口的守衛就認出了：`, missing `不` in `但這事實並一定代表` → `並不一定代表` (*not necessarily*), and grammar slip `習慣性的` → `習慣性地`; repaired TW S2T artifacts and variants `儘可能` → `盡可能`, `足夠支援` → `足夠支持` (*back him up*; kept genuine *support* in Conrad's question about `這次的支援`), `彙報` → `匯報` (*reported*), `訊號` → `信號` (*signal*), and `瞭解` → `了解`. Added idiom/slang tooltips for `迎刃而解`, `蹭`, and `打感情牌`. Kept the unnamed Territory Guard colleague and Clock Tower guard gender-neutral (no gendered pronouns in raw text). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 207 repairs: repaired author/homophone typos `完全退到康拉德那邊` → `推到` (*pin entirely on Conrad*), `來到羅恩神情` → `身前` (*walked right up in front of Ron*), `楞了一下` → `愣了一下` (*blinked in momentary surprise*), missing `人` in `只有極少數[人]知道`, and TW S2T homograph/artifact bugs `表情微松` → `微鬆` (*softened a fraction*) and `訊息` → `消息` (*news*); harmonized author slip `地球上` → `Blue Star` and shorthand `異獸` → `Aberrant Beasts` (`畸變獸`). Added idiom/colloquial tooltips for `嘴皮子太利索`, `恨不得要將他吃下去`, `說漏嘴`, and `滔天巨浪`. Kept Monte's unnamed squadmates gender-neutral (no gendered pronouns in raw text). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 208 repairs: repaired author/IME typos `楞了一樣` → `愣了一下` (*froze for a beat*), `展示來一下` → `展示了一下` (*briefly traced out*), Simplified leak `巨大沖擊` → `衝擊` (*heavy impact*), `憑心而論` → `平心而論` (*honestly speaking*), homophone typo `兩個傑森練手` → `聯手` (*two Jasons teaming up*), missing `上` in `實際[上]`, and TW variants `藉由` and `瞭解` → `了解`; preserved Ron's programmer term `程式` (`Pattern Program`). Harmonized narration to use `"Jason"` (not `"Uncle Jason"`). Stripped `【】` around `寒冰護體` (*Frost Body Protection*, italicized). Added idiom/slang/catchphrase tooltips for `看熱鬧不嫌事大`, `躍躍欲試`, `趕盡殺絕`, `攻敵必救`, `點到為止`, `開掛`, `輸得並不冤`, and `不是一個人在戰鬥` (famous Chinese sports-commentary catchphrase echoed in the title and final line). Added character `Igor` (`伊戈爾`, male; confirmed by repeated `他` in raw text). No new locations, factions, spells, or ranks.
- Chapter 209 repairs: repaired author/IME homophone typos `贏得那麼痛苦` → `贏得那麼痛快` (*win that easily/cleanly*), `這會兒這忙著` → `這會兒正忙著` (*was busy*), grammar slip `浮誇的尬笑兩聲` → `浮誇地尬笑兩聲`, `怎麼過了的了` → `怎麼過的了` (extra `了`), `還差詳細瞭解過` → `還詳細了解過` (extra `差`), and `定居一定形成的部落` → `定居一地形成的部落` (homophone typo echoing `定居一地` in the prior line); repaired TW variants `瞭解` (2×) → `了解`, `彙報` (2×) → `匯報` (*report*), `儘可能` → `盡可能`, and `牴觸` → `抵觸`; harmonized `超凡異獸` / `異獸` as *Transcendent Aberrant Beasts* and `荒野之民` as *Wastelanders*. Kept Monte's unnamed squadmates gender-neutral (no gendered pronouns in raw text). Added idiom/colloquial tooltips for `苦瓜臉` (*long, miserable face*) and `不夠人家打的`. Added terms `信標任務` (*Beacon Mission*), `信標` (*Beacon*), `巡視清理任務` (*Patrol-and-Clearing Mission*), and `超凡異獸` (*Transcendent Aberrant Beast*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 210 repairs: repaired author/IME homophone typos `領導衛隊` → `領地衛隊` (*Territory Guard*), `並有領地衛隊不同成員共同完成` → `並由` (*shared among different members of the Territory Guard*), `最後再叫你一個技巧` → `教你` (*teach you one last trick*), and `超遠感官作用` → `超越感官作用` (*beyond ordinary senses*); repaired TW S2T artifacts and variants `大機率` → `大概率` (*most likely*), `型別` → `類型` (*types*), `想像` → `想象` (*imagine*), and `藉助` → `借助` (*using*). Added idiom tooltips for `九死一生` (*brush with near-certain death*) and `春秋大夢` (*pipe dream*). Updated `信標` (*Beacon*) with its miniature iron clock-tower appearance. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 211 repairs: repaired author/IME typos `一開始的用什麼` → `一開始用什麼` (extra `的`), `花點實在打造一下` → `花點時間打造一下` (*spend a bit of time forging them*), `從未有哪一個` → `從未有哪一刻` (*never in a single moment*), measure-word slip `那個大樹` → `那棵大樹` (*that massive tree*), and Simplified leak `准備` → `準備`; repaired TW S2T artifacts and variants `支援` (2×) → `支持` (*support* from the territory's order), `座標` → `坐標` (*coordinates*), and `資訊` → `信息` (*sensory input/information*). Added idiom tooltips for `天賦異稟` and `望而卻步`. Added term `秩序之物` (*Object of Order*) and expanded `信標` (*Beacon*) with its origin and lifespan details. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 212 repairs: repaired TW S2T/computing artifacts `剪下力` → `剪切力` (*shear force*), `不可導函式` → `不可導函數` (*nowhere-differentiable function*), and TW variant `瞭解` (5×) → `了解`; repaired author/IME typos `嘗試嘗試著` (duplicated `嘗試`), `很順利的切斷` → `很順利地切斷` (`的` → `地`), `向那枯藤戰去` → `斬去` (*slashed toward*), `下一件` → `下一劍` (*next stroke*), `反應` → `反映` (*reflected*), `深處` (2×) → `身處` (*immersed in*), `毫無規律可以` → `毫無規律可言` (*no discernible pattern*), `打不算` → `算不上` (*nowhere close to*), `其加本質` → `其更加本質` (*deeper, more fundamental*), `實際` → `實際上`, and `用了次` → `用了一次`; harmonized author slip `地球上的` → `Blue Star`. Added idiom tooltip for `兩眼摸黑`. Added term `秩序之光` (*Light of Order*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 213 repairs: repaired author concept slips `徹底消滅秩序之源` → `混亂之源` (*Source of Chaos*) and `誕生新的秩序之源` → `混亂之源` (*a new Source of Chaos*); repaired author/IME typos `又相當一部分` → `有相當一部分` (*a considerable share*), `最三個信標` → `第三個信標` (*the third Beacon*), Simplified leak `准備` → `準備`, and TW S2T artifact `機率` → `概率` (*chance*); harmonized author slip `地球上的` → `Blue Star` and `古拉塔斯劍術研究會` → `Gustala Swordsmanship Research Society`. Added idiom/colloquial tooltips for `拿喬`, `不成氣候`, and `扳回一場`. Added term `龍嘯之力` (*Dragon-Roar Force*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 214 repairs: repaired author/IME homophone typos `在安放十三枚` → `再安放` (*thirteen more*), `沒有什麼意義` → `異議` (*no objection*), `防範起擴張` → `防範其擴張` (*guard against its expansion*), `類似的特效` → `特性` (*similar trait*), and `排出大量探索者` → `派出` (*send out a large wave of explorers*); repaired extra `的` in `不一定的是畸變`, minor `的` → `地` in `很好的回答了`, and duplicated intensifier `並不十分非常滿意` (*wasn't entirely satisfied*); repaired TW S2T artifacts and variants `座標` → `坐標` (*coordinates*), `儘量` → `盡量`, `物件` → `對象` (*assimilated subject*), `剷除` → `鏟除` (*wipe out*), and `洩露` → `泄露` (*leaking*). Stripped `【】` around `秩序-混亂` (*order-chaos structure*). Added idiom tooltip for `十死無生`. Added locations `Crimson Mist Hills` (`紅霞丘陵`) and `Dreaming Forest` (`迷夢森林`). No new named characters, factions, spells, ranks, or sex reveals.
- Chapter 215 repairs: repaired author/IME typos `全少了` → `全燒了` (*burned it to the ground*), `清剿野外學識` → `請教` (*learning wilderness lore*), name typo `阿本` → `阿貝` (*Abe*), and location typo `迷茫森林` → `迷夢森林` (*Dreaming Forest*); repaired TW S2T artifact `大機率` → `大概率` (*most likely*) and TW variant `瞭解` → `了解`. Added idiom/colloquial tooltips for `措手不及`, `凡事就怕認真`, and `順手宰了`. Added location `Evil Spirit Mine` (`邪靈礦坑`). No new named characters, factions, spells, ranks, or sex reveals.
- Chapter 216 repairs: repaired author/IME typos `地平線一下` → `地平線以下` (*below the horizon*), `沒必要再做多餘的時` → `沒必要再做多餘的事` (*no point wasting time on anything extra*), duplicated `損` in `損損毀信標` (*wrecked Beacon*), `原型` → `原形` (*original shape/beyond recognition*), `懸臂` → `旋臂` (*spiral arm* extending from the whirlpool), `依然發出了警報` → `已然發出了警報` (*Abe had already raised the alarm*), and Simplified leak `准備` → `準備` (*about to*); repaired TW S2T homograph/variants `週圍` → `周圍` (*nearby*) and `彙報` → `匯報` (*report*). Added cultural/meme/idiom tooltips for `君子不立危牆之下` (*Mencius*), `四十米的大刀` (*forty-meter blade* internet meme), and `十死無生`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 217 repairs: repaired author/IME typos `用上心頭` → `湧上心頭` (*surged up in his chest*), `蒙特甚至混亂之域的這些特性` → `深知` (*knew all too well*), `不顧怎麼說` → `不管怎麼說` (*either way*), and missing pronoun `他` in `或許[他]不敢在這樣的環境下抽離意識` (*he might not dare withdraw his consciousness*); repaired TW S2T artifacts and variants `大機率` (5×) → `大概率` (*almost certainly / very likely*), `剋制` → `克制`, `儘可能` → `盡可能`, and `瞭解` (2×) → `了解`. Preserved `介面` (*interface*, S2T of `接口`/`界面`) as Ron's explicit programmer metaphor (stripped `【】`). Added idiom tooltips for `責無旁貸`, `自求多福`, and `不了了之`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 218 repairs: repaired author/IME homophone typos `反應在混亂之域當中` → `反映` (*reflected inside the Domain of Chaos*), `也不用的要求` → `也有不同的要求` (*different requirements*), `措成的細繩` → `搓成的細繩` (*twine twisted from grass stems*), `還將瓶子放回皮兜` → `便將` (*tucked the vial back into the pouch*), `阿貝所的方向` → `阿貝所指的方向` (missing `指`, *where Abe's pointing*), `依然找不出` → `已然找不出` (*no longer remained*), and grammar slip `多的可怕` → `多得可怕` (*terrifying*); repaired TW S2T artifacts and homograph bugs `釋出命令` → `發布/下達命令` (*issue an order*), `指明瞭` → `指明了` (*pointed toward*), and `汙染秘紋迴圈` → `循環` (*looping circuit of Pollution Patterns*). Preserved `通訊協議` (*'communication protocol'*) and *control interface* as Ron's programmer metaphors. Added term `鍊金火種` (*Alchemical Kindling*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 219 repairs: repaired author/IME typos `混亂之地` (2×, lines 3–5) → `混亂之域` (*Domain of Chaos*), missing `在` in `出現[在]迷夢森林深處`, grammar slip `疑惑地目光` → `疑惑的目光`, `但從力量的角度看` → `單從力量的角度看` (*in sheer physical strength alone*), `本就沉著的心` → `沉重的心` (*already heavy heart*), extra `的` in `發揮的空間的`, `絲毫不看小覷對方` → `絲毫不敢小覷對方` (*didn't dare underestimate him*), and `必須` → `必需` (*strict necessity*); repaired TW S2T artifacts and homograph bugs `一齣` (author typo `一出` → S2T `一齣`) → `一處` (*an altar*) and `資訊` → `信息` (*information/detail*). Added idiom tooltip for `給情人抓癢一樣` (*tickling a lover*). Added terms `荒民戰士` (*Wastelander Warrior*) and `荒民長老` (*Wastelander Elder*). Updated `Aidan` (`艾丹`, sex still unspecified) to note squad membership and brief speech; kept the unnamed Wastelander Elder gender-neutral; no new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 220 repairs: repaired author/IME homophone typos `有一次閃避過後` → `又一次閃避過後` (*after dodging yet another blow*), `伸出混亂之域` → `身處混亂之域` (*inside a Domain of Chaos*), `不需要多少什麼` → `不需要多說什麼` (*no further words were needed*), `沒有任何彷彿的左胸` → `沒有任何防護的左胸` (*unguarded left chest*), `更多劍枝落到傷口` → `更多劍刃落到傷口` (*more sword edges*), measure-word typo `僅憑一隻巨斧` → `一柄/一把巨斧` (*with only one greataxe*), grammar slips `一味的` (2×) → `一味地`, and redundant `在` in `給在對方胸口上來一下`. Added idiom tooltip for `水潑不進` (*impenetrable barrier*). Added term `原始超凡武器` (*Primitive Transcendent Weapon*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 221 repairs: repaired author/IME homophone typos `這是` → `這時` (*by then*), duplicated `當然`, `隨機` → `隨即` (*immediately*), `直至` (2×) → `直指` (*straight for*), `一起` → `一切` (*this whole brutal struggle*), missing `與` in `或許是[與]特殊的本體狀態有關`, missing period after `叫了一聲`, and `偷冷一擊` → *blindside strike*; repaired TW S2T artifacts and homograph/variant bugs `闢至左腹` → `劈至左腹` (*cleaved*), `儲存` → `保存` (*carrying/storing*), `儘快` → `盡快` (*fast*), `資料` → `數據` (*data*), `引數` → `參數` (*parameters*), and `揹` → `背` (*his back*); harmonized author slip `地球` → `Blue Star` and `中階騎士` → `Mid-Rank Knights`. Added cultural/slang tooltips for `魔道` (*unorthodox dark arts*) and `老六` (*sneaky bastard lying in wait*). Added character `Kevin` (`凱文`, sex unspecified; killed in Ch. 221) and updated `Igor` (`伊戈爾`) as a Mid-Rank Knight. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 222 repairs: repaired author/IME homophone typos `荒民戰勝` → `荒民戰士` (*Wastelander warrior*), `所產的力量虛弱` → `所產生的力量虛弱` (missing `生`), `降對方` → `將對方` (*finish him*), duplicated/garbled `結局就能就要悲催了` → *their ending would be grim indeed*, `但以純粹的身體力量來看` → `單以純粹的身體力量來看` (echoing Ch. 219's `但從` → `單從`, *in sheer physical strength*), extra `下` in `眼下這種情況下`, missing verb in `所情緒` (*raw emotion laced through the cry*), `逃亡祭壇方向` → `逃往祭壇方向` (*flee toward the altar*), and `本就一件破爛不堪的胸口` → `本就已經破爛不堪的胸口` (*already-shredded chest*); repaired TW S2T artifacts and variants `侷促` → `局促`, `分佈` → `分布`, `視窗` → `窗口` (*window* of opportunity), `訊號` → `信號` (*signal*), and `溼潤` → `濕潤` (*slick*); harmonized `中階騎士` → `Mid-Rank Knights`. Added idiom/term tooltips for `最下乘`, `可一不可二`, and `觸他黴頭`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 223 repairs: repaired author/IME typos `毫無防護[的]脖頸` (missing `的`), half-width punctuation in `“投矛!”`, `只這種程度的攻擊` → `只是這種程度的攻擊` (*an attack that weak*), homophone typo `用身體當下這記攻擊` → `擋下` (*take/block the blow*), homophone typo `裝在了某種屏障之上` → `撞` (*striking a barrier*), and homophone typo `前途一邊光明` → `一片` (*a bright future ahead*); repaired TW S2T artifacts and variants `大機率` (3×) → `大概率` (*very likely*) and `臺階` → `台階` (*steps*). Stripped `【】` around `寒冰護體` (*Frost Body Protection*, italicized). Added slang/reference tooltips for `爆種`, `仇恨` (*aggro*), and `AT力場` (*'AT Field'*). Kept the unnamed Wastelander Elder gender-neutral; no new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 224 repairs: repaired author/IME homophone typos `外援不斷向外擴散` → `外緣` (*outer edge*), `掛在羅恩臉上` → `刮` (*scraped/stung across Ron's face*), `啟動重複之前戰術` → `企圖` (*trying to replay that tactic*), and `接著斧勢` → `藉著斧勢` (*rode the axe's momentum*); repaired missing `有` in `他又[有]什麼可怕的呢` (*what was there to be afraid of?*) and missing `人` in `其他[人]也只能`; repaired TW S2T artifacts and variants `臺階` → `台階` (*steps*) and `大機率` → `大概率` (*almost always*); harmonized `中階騎士` → `Mid-Rank Knights`. Added idiom tooltips for `暫避鋒芒` and `左支右絀`. Added character `Dadanai` (`達達奈`, male; confirmed by repeated `他` in raw text) and term `煙氣鎧甲` (*Smoke Armor*). Sex reveal: updated `荒民長老` (*Wastelander Elder*) to Male (`he/him`, confirmed by `不見他有任何起身的動作` in raw Ch. 224). No new locations, factions, spells, or ranks.
- Chapter 225 repairs: repaired author/IME homophone typos `一快小石子` → `一塊小石子` (*a small pebble*), `一旦脫離戰爭` → `一旦脫離戰陣` (*once he stepped outside the Battle Formation*), `一把撤出一個護符` → `一把扯出` (*yanked out a talisman*), and `這是這戰術` → `只是這戰術` (*only, to Ron, the plan...*); repaired Simplified leak `划著` → `劃著` (*arcing*); repaired TW S2T variants `丟擲` → `扔出/拋出` (*tossed*), `迴歸` → `回歸` (*back into*), and `儘快` → `盡快` (*as fast as you can*); harmonized `中階騎士` → `Mid-Rank Knight`. Added idiom/slang tooltips for `犯渾`, `長話短說`, and `莽出去`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 226 repairs: repaired author/IME typos `大地也只能看到眼前的一點異色` → `大抵` (*at best / probably could only see*), missing `上` in `實際[上]並不會有多麼危險` and `其身[上]蔓延出的`, and grammar slips `更準確的說` → `更準確地說` and stray `下` in `盡力讓自己不去想蒙特那邊的情況下`; repaired TW S2T artifacts and variants `大機率` (2×) → `大概率` (*almost certainly / strong chance*), `想像` → `想象`, `藉助` → `借助`, `悽慘` → `淒慘`, `執行` → `運行` (*execute/run*, preserved in Ron's programmer voice), `儲存` → `保存` (*store*), `連結` → `連接` (*linked*), `迴圈` → `循環` (*internal loops*), `彙報` → `匯報` (*report*), and `叢集` → `集群` (*clusters*). Stripped `【】` around `寒冰護體` (*Frost Body Protection*, italicized). Added phrase/idiom tooltips for `窺見到了敵人的底細` and `活蹦亂跳`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 227 repairs: repaired author/IME typos `從未有出現過` → `從未出現過` (extra `有`), `一味的逃跑` → `一味地逃跑`, `有一次險之又險地避開` → `又一次險之又險地避開` (*another lethal swing*), `也不定能堅持多久呢` → `也不一定能堅持多久呢` (missing `一`), and pronoun slip `更需要他` → `更需要它` (*it*, referring to the talisman); repaired Simplified leak `准備` → `準備` and TW S2T artifacts and variants `藉助` (2×) → `借助`, `聯絡` (3×) → `聯繫` (*connection/ties*), `儘快` → `盡快`, `叢集` → `集群` (*clusters*), `訊號` → `信號` (*signal*), and `想像` → `想象`. Added idiom tooltips for `驚鴻一瞥`, `牛鬼蛇神`, and `好事多磨`. Added character `Bran` (`布蘭`, sex unspecified; killed in Ch. 227). No new locations, factions, spells, ranks, or sex reveals.
- Chapter 228 repairs: repaired author/IME typos `臨時前` → `臨死前` (*just before dying*), `壓上一切` → `押上一切` (*stake everything*), `肯定不得到` → `肯定得不到` (*still wouldn't get*), `想著敵人最多的方向` → `向著敵人最多的方向` (*toward the thickest cluster of enemies*), `又怎麼可能不會其餘隊員的安危多幾份警惕` → `不對...多幾分` (*not watch...*), `甚至可能是致命` → missing `傷` (*fatal wound*), `接著側向的一點反作用裡` → `藉著...反作用力` (*rode the sideways recoil*), and TW S2T artifacts and variants `揹負` → `背負`, `大機率` → `大概率` (*almost certainly*), `儲存` → `保存` (*protect/preserve*), `劃不划算` → `划不划算` (*worth it*), `支援` → `支持` (*support/sustain*), and `儘可能` → `盡可能`. Added idiom/term tooltips for `有一個算一個`, `陽謀`, and `一鍋端`. Added character `Kanar` (`迦納爾`, male — confirmed by `壯漢` in Ch. 219 and `他` in Ch. 223; deceased Wastelander Warrior killed in Ch. 223) and term `勇毅爆發` (*Outburst of Valor*). No new locations, factions, spells, ranks, or sex reveals.
- Chapter 229 repairs: repaired author/IME typos `超祭壇方向` → `朝祭壇方向` (*toward the altar*), `最後一擊殺招` → `最後一記殺招` (*one last trump card*), `不顧一切的衝回來` → `不顧一切地衝回來`, `非常用力的吸氣` → `非常用力地吸氣`, `將至臨界點以下` → `降至臨界點以下` (*dropped below the threshold*), missing negation in `從一開始就[不]應該放任他們殺死之前那個荒民戰士` (*shouldn't have let them kill that first Wastelander warrior*), and Simplified leak `对方几乎` → `對方幾乎`; repaired TW S2T artifacts and variants `訊息` → `消息` (*good news*), `遠端武器` (2×) → `遠程武器` (*ranged weapons*), `物件` → `對象` (*target/vessel*), `臺階` (4×) → `台階` (*steps*), `不分型別` → `不分類型` (*didn't discriminate by type*), and `即時` → `實時` (*real-time*). Added idiom tooltips for `攻敵必救`, `瞻前顧後`, `刀山火海`, and `得不償失`. Added character `Gianhamonos` (`吉安哈摩諾斯`, male — Wastelander Elder `荒民長老` confirmed male by `他` in Ch. 224) and cross-referenced him in the `荒民長老` term entry. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 230 repairs: repaired author/IME homophone typos `否則證明對上的話` → `否則正面對上的話` (*in a head-on clash*), `依然激發` → `已然激發` (*already engaged/activated*), `碗裝凹坑` → `碗狀凹坑` (*bowl-shaped hollow*), `羅恩也並非發現` → `羅恩也並未發現` (*didn't notice*), missing `上` in `實際[上]大多數情況下`, duplicated `這` in `這這麼離奇的現象`, and missing verb in `高頻震盪的劍尖[切割/切開]對方骨骼的聲音` (*the high-frequency vibrating tip slicing clean through bone*); repaired TW S2T variants `臺階` → `台階` (*steps*) and `即時` → `實時/即時` (*on the fly*). Added idiom tooltips for `活蹦亂跳` and `浮出水面`. Kept `Dragon-Roar Secret Sword` plain as a weapon and italicized `*Smoke Armor*` as a spell. Updated `Gianhamonos` (`吉安哈摩諾斯`) to deceased after Ron slew him in Ch. 230. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 231 repairs: repaired author/IME typos `自由有多痛苦` → `自由有多痛快` (*how exhilarating freedom felt*, echoing Ch. 209's `痛苦`/`痛快` slip), `收刮戰利品` → `搜刮戰利品` (*looting the spoils*), `主動破開空間立刻` → `主動破開空間離開` (*leaving proactively*), `但去前提是` → `但其前提是` (*the catch/prerequisite*), extra `了` in `用身體合力的凝聚了來引導`, missing `的` in `仍未完全停下[的]儀式`, and missing `上` in `實際[上]`; repaired TW S2T artifacts and homograph/variant bugs `機率` → `概率` (*odds*), `訓練專案` → `訓練項目` (*training curriculum*), `出現瞭` → `出現了` (*rippled*), `彙報` → `匯報` (*reported*), and `暗歎` → `暗嘆`. Harmonized `中階騎士` → `Mid-Rank Knight`. Added idiom/slang tooltips for `不作二想` and `腦殼疼`. Added term `意念合一` (*Unity of Mind and Will*). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 232 repairs: repaired author/IME typos `就想在進階騎士之前` → `就像在進階騎士之前` (*just as*), `侵到近前` → `欺到近前` (*closing the distance*), `破空空間` → `破開空間` (*tear open space*), `一種隊員` → `一眾隊員` (*the rest of the squad*), `混亂之前前` → `混亂之域前` (*before falling into the Domain of Chaos*), `吹響口中` → `吹響口哨` (*blew a sharp whistle*), `長命不滅` → `長明不滅` (*near-eternal*), `在麻煩` → `再麻煩` (*extra hassle later*), `這支隊友` → `這支隊伍` (*this squad*), `對別個內情` → `對背後內情/對別的內情` (*underlying details*), missing `方` in `不等對[方]詢問`, and location name slip `迷茫森林` → `迷夢森林` (*Dreaming Forest*); repaired TW S2T artifacts and variants `臺階` → `台階` (*steps*), `彙報` (2×) → `匯報` (*report*), `訊號` → `信號` (*signal*), `迴歸` → `回歸` (*return*), `訊息` → `消息` (*news*), and `侷限性` → `局限性` (*limitation*). Harmonized `中階騎士` → `Mid-Rank Knight`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 233 repairs: repaired author/IME typos `那天就是` → `那他就是` (*then he would be*), `荒民之民` → `荒野之民` (*Wastelanders*), `會和` → `會合` (*rejoin*), and missing `上` in `實際[上]卻又不能這麼說`; harmonized `荒原之民` → `Wastelanders` and `中階騎士` → `Mid-Rank Knights`; repaired TW S2T artifacts and variants `許可權` → `權限` (*authority*), `大機率` → `大概率` (*almost certainly*), `彙報` (4×) → `匯報` (*report*), `瞭解` → `了解`, `儘量` → `盡量`, `支援` → `支持` (*backing*), and `資訊` → `信息`. Added idiom/colloquial tooltips for `非親非故`, `節外生枝`, `拍拍屁股走人`, and `穿小鞋`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 234 repairs: repaired author/IME homophone typos `僅全力配合` → `盡全力配合` (*cooperate with everything we have*), `而現在要在派出` → `而現在要再派出` (*commit even more manpower*), extra `的` in `準備的應對畸變獸`, and missing `上` in `實際[上]`; repaired TW S2T variants `瞭解` (2×) → `了解` and `剋制` → `克制`; harmonized `古拉塔斯` → `Gustala`, `荒野之民` → `Wastelanders`, and `中階騎士` → `Mid-Rank Knight`. Added idiom tooltip for `支離破碎`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 235 repairs: repaired author/IME typos `很有中不安的情緒` → `很有一種不安的情緒` (*a real unease*), `隨機加快了腳步` → `隨即加快了腳步` (*quickened his pace*), and `未藏劍而煩惱` → `為藏劍而煩惱` (*fret over how to hide his sword*). Added colloquial/trope tooltips for `大大咧咧`, `死精死精的`, and `隨身空間`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 236 repairs: repaired author/IME typos `地球人普通人` → harmonized to `Blue Star` (*ordinary people back on Blue Star*, duplicated `人`), missing `上` in `而他實際[上]也並不需要`, `組成特定的秩序結果` → `組成特定的秩序結構` (*orderly structures*), duplicated `就是` in `其次就是就是`, `這方面羅恩決定` → `這方面羅恩覺得` (IME homophone typo, *Ron reckoned*), `一片一片的推動` → `一片一片地推動` (`的` → `地`), and `被羅恩可以挑選出來的` → `被羅恩刻意挑選出來的` (*deliberately chosen*); repaired TW S2T artifacts and homograph/variant bugs `併產生` → `並產生` (*and produce*), `實驗平臺` → `實驗平台` (*experimental platform*), `執行軌道` → `運行軌道` (*operating orbits*), and `叢集` → `集群` (*cluster*). Added idiom/slang/trope tooltips for `雷打不動`, `蹭`, `隨身空間`, and `若即若離`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 237 repairs: repaired author/IME typos `莫名奇妙` → `莫名其妙` (*inexplicably*), stray extra `給` in `給被他命名為“冰墩墩”的超凡生物`, `催口哨` → `吹口哨` (homophone typo, *whistling*), and `地球上的科技` → harmonized to `Blue Star`; repaired Simplified leak `准備` → `準備` and TW S2T artifacts/variants `區域性` → `局部` (*locally*), `丟擲` → `拋出/扔出` (*flung out*), `資訊` (2×) → `信息` (*information/details*), and `隻給` → `只給` (*only handed over*); harmonized `荒野之民` → `Wastelanders`, `中階騎士` → `Mid-Rank Knight`, and `高階騎士` → `High-Rank Knight`. Harmonized narration to use `"Jason"` (not `"Uncle Jason"`). Stripped `【】` around `寒冰護體` (*Frost Body Protection*, italicized). Added cultural/slang/trope tooltips for `冰墩墩` (*Bing Dwen Dwen*), `擼得飛起`, `大電燈泡`, and `偉力歸於自身`. Added entries for `Bing Dwen Dwen` (`冰墩墩`, sex unspecified), `Gal` (`加爾`, sex unspecified), and `Ned` (`耐德`, sex unspecified). No new locations, factions, spells, ranks, or sex reveals.
- Chapter 238 repairs: repaired author/IME typos `內部驚還殘存著` → `內部竟還殘存著` (*surprisingly, still held*), `荒民之民` → `荒野之民` (*Wastelanders*, matching Ch. 233), `鐵仗` → `鐵杖` (*iron staff*), and transposed name slip `阿納塔西` (2×) → `阿塔納西` (*Athanasi*); repaired TW S2T artifacts/variants `儲存較為完好的建築` → `保存較為完好的建築` (*intact/well-preserved buildings*, automated `保存` → IT `儲存` collision), `儘可能` → `盡可能` (*as calmly as he could*), `聯絡` (2×) → `聯繫` (*contact/reach out to*), `即時出手` → `即刻出手` (*strike immediately*), and `剋制` → `克制` (*curb/restrain*). Converted `不到5里路` to metric (*less than two and a half kilometers*) consistent with Ch. 55, 60, and 184. Harmonized `救世會` → `Church of World Salvation`, `中階騎士` → `Mid-Rank Knight`, and `高階騎士` → `High-Rank Knight`. Added idiom tooltips for `令行禁止` and `喪家之犬`. Added character `Elder Tam` (`塔姆長老`, male — confirmed by `老者` and `他`) and term `神域` (*Divine Domain*); updated `Gal` and `Ned` notes (both remain `Unspecified`). No new locations, factions, spells, ranks, or sex reveals for existing characters.
- Chapter 239 repairs: repaired author/IME typos `那隻商隊` → `那支商隊` (measure word slip `隻` → `支`), `目標直至東邊的神罰之地` → `目標直指東邊的神罰之地` (*aimed straight at the Land of Divine Punishment to the east*), `擅自動手打算大人的計劃` → `擅自動手打亂大人的計劃` (*wrecking/disrupting your plans*), and transposed name slip `阿納塔西` (2×) → `阿塔納西` (*Athanasi*); repaired TW S2T artifacts/variants `瞭解` → `了解` and `訊息` (2×) → `消息` (*news/word*). Harmonized `救世會` → `Church of World Salvation`, `荒民` / `荒野之民` → `Wastelanders`, `東境大開拓` → `Great Eastern Expansion`, and `高階騎士` → `High-Rank Knight`. No new characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 240 repairs: repaired author/IME typos `報道` (2×) → `報到` (*check in / report in*), `既有可能` → `即有可能` (*could easily / might well*), and `合理進度` → `合力進度` (*unified-force progress*); repaired TW S2T artifacts/variants `更多隻是` → `更多只是` (*mostly just*), `即時` → `實時` (*in real time*), and `支援` (2×) → `支持` (*backing/support* and *hold out/last*). Added idiom tooltips for `火熱朝天` (variant of `熱火朝天`) and `形似西瓜皮`. Kept `Gal` (`加爾`) gender-neutral (sex still `Unspecified`). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 241 repairs: repaired author/IME typos `不再是想過去` → `不再是像過去` (*no longer like before*), `事先指定` → `事先制定` (*enacted in advance*), missing `是` in `也就[是]說` (*in other words*), `大張旗鼓的進攻` / `堅定的執行` (`的` → `地`), missing `只` in `羅恩也[只]能用一句` (*could only*), and `還要在往南` → `還要再往南` (*further south*); repaired TW S2T artifacts/variants `迴圈` → `循環` (*cycle*) and `儘可能` → `盡可能` (*as many as possible*). Added idiom/colloquial tooltips for `兩眼摸黑`, `不教而誅`, `走一步是一步`, `大張旗鼓`, and `一潭死水`. Added location `Ruins Forest` (`遺蹟森林`). No new named characters, factions, spells, ranks, or sex reveals.
- Chapter 242 repairs: repaired author/IME typo `神經不由得崩到了極限` → `神經不由得繃到了極限` (*nerves stretched to the breaking point*); repaired TW S2T artifacts/variants `視窗期` → `窗口期` (*window of opportunity*) and `聯絡` → `聯繫` (*contact*). Kept `後續支援` (*reinforcements/support*) and `毛髮` (*fur*) as genuine matches. Harmonized `中階騎士` → `Mid-Rank Knight` and `騎士小隊` → `Knight Squad`. Added idiom tooltips for `一馬當先` and `電光石火間`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 243 repairs: repaired author/IME typos `更被說` (2×) → `更別說` (*let alone*), `過一邊` → `過一遍` (*run through once*), `還未收到致命傷害` → `還未受到致命傷害` (*suffered no fatal injury*), missing `的` in `以羅恩等人[的]實力`, missing `過` and extra `的` in `凝聚超[過]全身80%的力量才能`, `即便` → `既然` (*since*), and `便對` → `面對` (*face*); repaired TW S2T artifacts/variants `即時調整` → `實時調整` (*in real time*), `瞭解過` → `了解過`, and `彙報` → `匯報` (*report*). Preserved `永動機` (*perpetual motion machine*) as Ron's modern physics reference. Added idiom tooltip for `七零八落`. Kept `Gal` (`加爾`) and `Ned` (`耐德`) gender-neutral (`Unspecified`). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 244 repairs: repaired author/IME typos `超凡武器的的意義` (duplicated `的`), `接著衝勢一劃` → `藉著衝勢一劃` (*riding his momentum*), `對此事的人類騎士` → `對此時的人類騎士` (*to the human knights right now*), missing `可以` in `騎士完全[可以]憑藉戰陣跨階而戰`, and `也即` → `也就是` (*meaning*); repaired Simplified leak `自愈` → `自癒` and TW S2T variants `儘快` → `盡快`, `儘可能` → `盡可能`, `讚歎` → `讚嘆`, and `令人驚歎` → `令人驚嘆`. Harmonized `初階騎士` / `中階騎士` → `Junior Knights` / `Mid-Rank Knights`. Converted `一尺半` to metric (*roughly half a meter*). Preserved `bug` as a modern gaming/programmer loanword. Added idiom tooltips for `心如止水` and `面目全非`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 245 repairs: repaired author/IME homophone typo `完全沒有半點暴露` → `完全沒有半點保留` (*didn't hold back a single ounce*) and punctuation slip `準備撤離伊戈爾，把劍拿回來` → `準備撤離。伊戈爾，把劍拿回來`; repaired TW S2T artifacts and variants `彙報` (3×, title & body) → `匯報` (*report*), `持續執行到現在` → `持續運行到現在` (*operating/running*), `儲存` (2×) → `保存` (*stored/kept*), `想像` → `想象`, and `儘快` → `盡快`. Converted `一斤`/`十斤` to metric (*half a kilogram* / *five kilograms*). Preserved modern metaphor `按下暫停鍵` (*hit the pause button*). Stripped `【】` around `*Frost Body Protection*`, `*Body-Refining Art*`, and `*Fire-Concealing Method*` (italicized) and plain `Pattern Program` / `Dragon-Roar Secret Sword`. Added idiom tooltip for `不共戴天`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 246 repairs: repaired author/IME typos `在和他們換班` → `再和他們換班` (`在` → `再`, *swap shifts*), stray extra `與` in `快速轉化與為生命能量` → `快速轉化為生命能量` (*convert into Life Energy*), missing `的` in `連很多正式騎士都沒有[的]血脈秘法都有了`, and `回復` → `恢復` (*recovered*); repaired TW S2T artifacts and variants `迴圈` → `循環` (*circulation*), `訊號` (2×) → `信號` (*signal*), and `聯絡` → `聯繫` (*coordinate/contact*). Stripped `【】` around `*Frost Body Protection*` and italicized `*Fire-Kindling Potion*`, `*Fire-Concealing Method*`, and `*Frost Breathing*`. Formatted the decoded bone-whistle alert as a blockquote. Added colloquial/slang tooltips for `稀裡糊塗的在夢裡就死了` and `真·新人`. Added character `Eugene` (`尤金`, sex `Unspecified`) to Section 1. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 247 repairs: repaired author/IME typos `之後也沒在堅持什麼` → `之後也沒再堅持什麼` (`在` → `再`, *didn't press the matter any further*), `感官收到壓制` → `感官受到壓制` (*senses suppressed*), and `只有時不時想起的骨哨聲` → `只有時不時響起的骨哨聲` (*rising from time to time*); repaired TW S2T artifacts and variants `訊息` (2×) → `消息` (*news*), `訊號` (3×) → `信號` (*signal*), `予以支援` → `予以支持` (*back that choice*; preserved genuine `支援` for *reinforcements*), `大機率` → `大概率` (*almost certainly*), and `逕自` → `徑自`. Harmonized `救世會` → `Church of World Salvation`. Added idiom/slang tooltips for `視死如歸`, `三言兩語`, `明牌`, and `不謀而合`. Kept `Eugene` gender-neutral (`Unspecified`); confirmed Eugene's squad's unnamed liaison as male (`he/him`, via `他立刻吹響骨哨` in raw line 83). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 248 repairs: repaired author/IME typo `持續不斷地製作者火把` → `持續不斷地製作著火把` (*making torches*); repaired TW S2T artifacts and variants `訊息` (2×) → `消息` (*word/news*) and `驚歎` → `驚嘆` (*marveling*); preserved genuine `支援` (*reinforce/support*). Harmonized `中階騎士` → `Mid-Rank Knight` and `騎士小隊` → `Knight Squad`. Added idiom tooltips for `沒有半點折扣`, `一合必敗`, and `一觸即潰`. Confirmed `Eugene` (`尤金`) as Male (`he/him`, via `他帶著自己的隊員在一旁掠陣`) and updated his Section 1 entry. Added terms `迷霧世界` (*Mist World*) and `秩序之陣` (*Formation of Order*) to Section 3. No new named characters, locations, or factions.
- Chapter 249 repairs: repaired TW S2T artifacts and variants `儘快` → `盡快` (*as fast as you can*), `機率` → `概率` (*chance*), and `大機率` → `大概率` (*very unlikely* in context). Stripped `【】` around `*Body-Refining Art*` and italicized `*Frost Breathing*`. Added idiom/slang tooltips for `以戰養戰` and `放水`. Kept Eugene's unnamed messenger and the hidden intruder gender-neutral. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 250 repairs: repaired author/IME typos `只掛著少血爛肉` → `只掛著少許爛肉` (*only sparse shreds of rotting flesh clinging to the bone*), `或許是為觸及到對方體內的淨肉` → `或許是未觸及到對方體內的淨肉` (*perhaps because they hadn't touched the Purified Meat inside*), `消耗的少得多` → `消耗得少得多` (`的` → `得`), and `下降地不多` → `下降得不多` (`地` → `得`); repaired TW S2T artifacts and variants `訊息` → `消息` (*news*), `想像` → `想象`, `聯絡` → `聯繫` (*check in with / contact*), and `儘快` → `盡快` (*as fast as we can*). Stripped `【】` around `*Body-Refining Art*` and `*Frost Body Protection*` (italicized); kept `Pattern Program` plain Title Case. Harmonized `Ruins Forest` (`遺蹟森林`), `Gnarlwood Forest` (`虯木森林`), and `Knight Squads` (`騎士小隊`). Added idiom/euphemism tooltips for `放水`, `呈一個西瓜皮的形狀`, and `轉移` (noting the title's playful `戰略轉進`). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 251 repairs: repaired author/IME typos `貫徹了` → `貫穿了` (*pierced straight through*), `那兩隻隊伍` → `那兩支隊伍` (`隻` → `支` measure word slip); repaired TW S2T artifacts and variants `即時調整` → `實時調整` (*in real time*), `雷射` → `激光` (*laser-like*, preserved as Ron's modern metaphor), `好訊息` → `好消息` (*good news*), `先回復` → `先恢復` (*recover first*), and `訊號` → `信號` (*signal*). Stripped `【】` around `'Earth-2, Wind-4'` Battle Formation position. Added idiom tooltip for `重賞之下必有勇夫`. Added characters `Bater` (`巴特爾`, sex `Unspecified`) and `Agula` (`阿古拉`, sex `Unspecified`) to Section 1, and terms `寒冰射線` (*Frost Ray*) and `金榛酒` (*Goldhazel Liquor*) to Section 3. Noted Ch. 251 appearance of squad member `Bulin` (`布林`, male via `他`) in Eugene's squad under `Bulin`'s Section 1 entry (likely author name reuse with Captain Bulin from Ch. 87). No new locations, factions, ranks, or sex reveals for existing characters.
- Chapter 252 repairs: repaired author/IME typos `十幾分鍾` → `十幾分鐘`, `一些列` → `一系列` (*a series of*), `一箇中階騎士` → `一個中階騎士`, and missing `上` in `實際[上]在這裡`; repaired TW S2T artifacts and variants `很好回覆` → `很好恢復` (*easy to restore*; preserved genuine `回覆` for *reply/word* in the next exchange), `藉助` → `借助`, `最多隻要` → `最多只要` (*only*), and `極大機率` / `大機率` (3×) → `大概率` (*very likely / almost certainly*). Preserved genuine physics terms `多普勒測速法` (*Doppler velocimetry*) and `物理量` (*physical quantity*). Harmonized `Mid-Rank Knights`, `High-Rank Knight`, `Formal Knights`, `Quasi-Knights`, `Knight Squads`, `Gnarlwood Forest`, and `Malin Merchant Guild`. Added term `多普勒測速法` (*Doppler Velocimetry*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 253 repairs: repaired author/IME typos `一箇中階騎士` → `一個中階騎士`, `被跑過來的帶血組織` → `被拋過來的帶血組織` (*tossed over*), `立刻就上去一件` → `立刻就上去一劍` (*with a single stroke*), `從那塊血肉從中間一分為二` → `將那塊血肉從中間一分為二` (*cleaved in two*), garbled `被刺啦血肉包裹住` (*ragged, bloody flesh*), `不屬於任何人` → `不遜於任何人` (*second to none*), `或者他只在外物層面` → `或者說` (*in other words*), `不算頂尖的實力` → `不算頂尖的勢力` (*not even top-tier*), `這個西斯領` → `這和西斯領` (*the contrast with Sis Territory*), `才就有領主` → `才只有領主` (*only the Lord*), and `收益多少` → `受益多少` (*profited from*). Harmonized `古拉塔斯` → `Gustala`, `東境開拓計劃` → `Great Eastern Expansion`, `初階騎士` → `Junior Knight`, `Mid-Rank Knight`, `High-Rank Knight`, `Formal Knight`, `Knight Squad`, `Transcendent Weapon`, `Transcendent Bloodline`, `Bloodline Technique`, `Battle Formation`, `Malin Merchant Guild`, and `Gnarlwood Forest`. Kept unnamed Malin Merchant Guild Mid-Rank Knights gender-neutral (no sex confirmed in raw text). Added idiom/slang tooltips for `猴版隊伍`, `風口起飛的豬`, `分母`, and `分分鐘`. Added term `超凡戰技` (*Transcendent Combat Technique*) to Section 3. No new named characters, locations, factions, ranks, or sex reveals.
- Chapter 254 repairs: repaired author/IME homophone typos `不過再隊內討論後` → `不過在隊內討論後` (`再` → `在`, *after talking it over within the squad*), `天空終於不再是一旁黑暗` → `一片黑暗` (`旁` → `片`, *a solid wall of darkness*), grammar slips `光明正大的` (2×) → `光明正大地`, and TW S2T artifacts/variants `但這隻能作為` → `只能` (`隻` → `只`, *only*), `片刻功夫` → `片刻工夫`, and `盡管` → `儘管`. Harmonized `Mid-Rank Knight`, `High-Rank Knight`, `Newly Promoted Knight`, `Quasi-Knight`, `Battle Formation`, `Malin Merchant Guild`, `Gnarlwood Outpost`, `Gnarlwood Forest`, `Ruins Forest`, `Royal Capital`, `Purified Meat`, and `Aberrant Beast Invasion`. Kept Sven's five squadmates and unnamed Territory Guard soldiers gender-neutral (no sex confirmed in raw text); re-confirmed `Eugene` (`尤金`) as Male via `他`. Added idiom/colloquial tooltips for `起床氣`, `魚肚白`, `灰溜溜地逃回`, and `另眼相待`. Added character `Sven` (`斯汶`, male — confirmed by multiple `他` in raw Ch. 254) to Section 1 with blank override. No new locations, factions, spells, or ranks.
- Chapter 255 repairs: repaired author/IME typos `天賦不加` → `天賦不佳` (*talent fell short*), `不敢往下定論` → `不敢妄下定論` (*didn't dare jump to conclusions*), `建議的木質營房` → `簡易的木質營房` (*makeshift wooden barracks*), `放下吧` → `放心吧` (*relax/don't worry*), grammar slip `表現的過於明顯` → `表現得過於明顯`, and TW S2T variants `瞭解` → `了解`, `想像` (2×) → `想象`, and `彙報` (2×) → `匯報`. Harmonized `High-Rank Knight`, `Great Knight`, `Mid-Rank Knight`, `Pollution Patterns`, `Wastelanders`, `Malin Merchant Guild`, `Ruins Forest`, `Purified Meat`, `Aberrant Beast`, and `Domain of Chaos`. Added idiom/colloquial tooltips for `微時`, `貴人拉一把`, `波詭雲譎`, and `虛晃一槍`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 256 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug `看火計程車兵` → `看火的士兵` (*the soldier tending the fire*), author/IME typos `驅趕四肢強化` → `軀幹四肢強化` (*torso and limbs*), `不適用秘法` → `不使用秘法` (*without actively using the secret art*), `專研呼吸法` → `鑽研呼吸法` (*studying deeply*), `行秩序之力` → `行秩序之事` (*practicing Order*), `一經而過` → `一掠而過/擦肩而過` (*moved right on*), and TW S2T artifacts/variants `資料` → `數據` (*data*), `藉助` → `借助`, `磨鍊` → `磨練`, `儘可能` → `盡可能`, and `大機率` → `大概率` (*almost certainly*). Stripped `【】` around `*Body-Refining Art*` and `*Frost Body Protection*` (italicized); italicized `*Frost Breathing Method*` and `*Fire-Kindling Potion*`. Harmonized `Formal Knight`, `Quasi-Knight`, `Fire Beef`, `Life Energy`, `Power of Order`, `Body Patterns`, `Bloodline Technique`, `Transcendent Bloodline`, `Bloodline Awakening`, `Eternal Ice`, `Bing Dwen Dwen`, `Territory Guard`, and `Kingdom of Helius`. Kept the unnamed Quasi-Knight cook soldier gender-neutral (no sex confirmed in raw text). Added idiom/colloquial tooltips for `抽獎` and `臨時抱佛腳`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 257 repairs: repaired three classic `69shuba.tw` `計程車` splitting `的士` bugs (`前來兌換、支取資源計程車兵` → `的士兵`, `站在他前面計程車兵` → `的士兵`, `至少也得是兩年以上計程車兵` → `的士兵`), author/IME typos (`開啟得次數` → `打開的次數`, `還是可以再去另一次的話` → `再去領一次的`, `自己有兌換了一瓶` → `自己又兌換了一瓶`, `三步並做兩步` → `三步並作兩步`), and TW S2T artifacts/homographs (`開啟瓶子` / `開啟“瓶子”` → `打開`, `大機率` → `大概率`, `將火牛肉乾掉了` → `干掉` *polished off*, `不明白髮生了什麼事` → `不明白發生了什麼事`, `好訊息` → `好消息`). Stripped `【】` around `*Fire-Concealing Method*` (italicized); italicized `*Fire-Kindling Potion*` and `*Frost Breathing*`. Harmonized `Formal Knight`, `Quasi-Knight`, `Transcendent Weapon`, `Fire Beef`, `Life Energy`, `Power of Order`, `Sis Territory`, and `Jason`. Kept both quartermasters gender-neutral (no sex confirmed in raw text); confirmed camp announcer as Male via `他`. Added idiom tooltip for `沒有後悔藥吃`. Added character `Zain` (`扎因`, male — confirmed by `大叔` and `他`) to Section 1 with blank override. No new locations, factions, spells, or ranks.
- Chapter 258 repairs: repaired author/IME typos (`但有超凡武器` → `但由於超凡武器`, `等到第二天` → `等到第二年` *the following year*, `一隻燃火藥劑` → `一支燃火藥劑`, `對於一種騎士而言` → `一眾騎士`, `即便他不會兌換任務物資` → `沒有兌換`, and homophone typo `而不是第一種的積累` → `雞肋` *a half-measure barely worth keeping*), and TW S2T artifacts/variants (`宣佈這一訊息` / `得知這一訊息` → `消息`, `儘可能` → `盡可能`, `存活機率` → `存活概率`). Harmonized `地球上` (2×) → `Blue Star`, `初階騎士` → `Junior Knight`, `中階騎士` → `Mid-Rank Knight`, `正式騎士` → `Formal Knight`, `超凡武器` → `Transcendent Weapon`, `功績點` → `Merit points`, `領地比武大會` → `Martial Tournament`, `混亂之域` → `Domain of Chaos`, `麥林商會` → `Malin Merchant Guild`, `西斯領` → `Sis Territory`, and `領地衛隊` → `Territory Guard`. Stripped `【】` around `*Frost Body Protection*` (italicized) and italicized `*Fire-Kindling Potion*`. Kept the quartermaster and unnamed soldiers gender-neutral. Added slang/idiom tooltips for `分霸` and `雞肋`. Added term `超凡防具` (*Transcendent Armor*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 259 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`呼聲統一計程車兵方陣` → `的士兵方陣` *ranks of soldiers roaring in unison*), author/IME typos (`兌換超凡武器是功績不夠了` → `時`, `你們也可以去軍需處另一件超凡武器` → `領` *check out*, `一箇中年人` → `一個中年人`), and TW S2T artifacts/variants (`高臺` 2× → `高台`, `這話一齣` → `這話一出`, `彙報` 2× → `匯報`). Preserved genuine programmer/networking term `斷點續傳` (*resumable download*). Stripped `【】` around `*Frost Body Protection*` (italicized); harmonized `Transcendent Weapon`, `Transcendent Patterns`, `Body Patterns`, `Merit points`, `Quartermaster's Office`, `Aberrant Beasts`, `Sis Territory`, `Territory Guard`, `Ruins Forest`, `Bing Dwen Dwen`, `Waynes`, and `Monte`. Kept unnamed Territory Guard soldiers and `Bing Dwen Dwen` gender-neutral. Added idiom/term tooltips for `登高一呼`, `軍心可用`, `斷點續傳`, `說穿了一文不值`, and `意氣風發`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 260 repairs: repaired TW S2T artifacts/variants (`顯示的資料` → `顯示的數據` *data* on the Attribute Panel, `磨鍊` → `磨練` *hone/refine*) and author/IME typos (`抓住實際` → `抓住時機` *seize the opening/moment*, missing `人` in `其他[人]也跟了上來`). Formatted Attribute Panel readout `Unified Force Progress: 97%!` as a blockquote. Stripped `【】` around `*Body-Refining Art*` (italicized) and kept `Pattern Program` plain Title Case; italicized `*Fire-Kindling Potion*`. Harmonized `Life Seed`, `Life Energy`, `Newly Promoted Knight`, `Formal Knight`, `Quasi-Knight`, `Quartermaster's Office`, `Purified Meat`, `Transcendent Weapon`, `Pollution Patterns`, `Domain of Chaos`, `Order Faction`, `Ruins Forest`, `Sis Territory`, `Kingdom of Helius`, `Ron`, and `Monte`. Added proverb/idiom tooltips for `謀事在人，成事在天` and `隨波逐流`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 261 repairs: repaired TW S2T artifacts/variants (`保持聯絡` → `保持聯繫` *stay coordinated*, `區域性` 2× → `局部` *on a local scale* / *local skirmishes*, `訊號` → `信號` *signal*, `啟用` → `激活` *stirred/awakened*, `連線不到` → `連接不到` *connect to*) and author/IME typo (`多於變化` → `多變/富於變化` *rich in strange variation*). Harmonized `救世會` → `Church of World Salvation`, `Sis Territory`, `Malin Merchant Guild`, `Gnarlwood Forest`, `Battle Formation`, `High-Rank Knight`, `Aberrant Beasts`, `Combat Form`, `Metamorphosed Beasts`, `Morning Star`, `Pollution Patterns`, `Divine Domain`, `God of Redemption`, `Elder Tam`, `Ionel`, `Waynes`, `Monte`, `Igor`, `Abe`, and `Ron`. Preserved modern metaphor `生命的密碼` (*code of life*). Kept the unnamed bare-chested Wastelander warrior, Ionel's three subordinates, and the Great God of the Wilderness (`荒野大神`) gender-neutral. Added idiom tooltips for `飢渴難耐` and `四肢發達、頭腦簡單`. Added terms `荒野大神` (*Great God of the Wilderness*), `神域之力` (*Power of the Divine Domain*), and `偽神域` (*false Divine Domain*) to Section 3. No new named characters, locations, factions, or sex reveals.
- Chapter 262 repairs: repaired TW S2T artifacts/variants (`不支援` → `不支持` *could not support*, `引數` → `參數` *parameters*, `最佳化改進` → `優化改進` *refined/improved*, `藉助` / `藉由` → `借助` / `借由`, `資訊` 3× → `信息` *information/intel*, `訊號` 3× → `信號` *signal*) and author/IME typos (missing `面` in `另一方[面]`, `向之前蒙特小隊體驗過的那樣` → `像`, `受到新的變陣通知` → `收到`, measure word drift `兩隻畸變獸` 2× → `兩頭畸變獸`). Preserved genuine physics terms (`friction`, `reaction force`, `parameters`, `thought experiment`). Stripped `【】` around `*Frost Body Protection*` (italicized); harmonized `High-Rank Knight`, `Great Knight`, `Knight Squad`, `Quasi-Knight Squad`, `Battle Formation`, `Power of Order`, `Transcendent Weapon`, `Aberrant Beast`, `Metamorphosed Beast`, `Bloodline Awakening`, `Bing Dwen Dwen`, `Malin Merchant Guild`, `Sis Territory`, `Kingdom of Helius`, `Six Nations of the Continent`, `Morris`, `Monte`, `Abe`, and `Ron`. Added idiom/colloquial tooltips for `乾瞪眼` and `頭大`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 263 repairs: repaired TW S2T artifacts/variants (`聯絡` → `聯繫` *connection*, `燻出來` → `薰出來` *smoke out*, `資訊` 5× → `信息` *information/intel*, `大機率` → `大概率` *almost certainly*, `瞭解` → `了解` *know/understand*) and author/IME typos (`連高階騎士都不低的存在` → `不敵` *could scarcely beat*, `那兩頭蛻變獸，應該就是之前戰場資訊同步中被牽制的那兩頭` → `那頭蛻變獸……那兩頭之一` *this Metamorphosed Beast had to be one of the pair pinned down*, `再拿錘子敲擊` → `在` *pounding*, extra `就` in `沒心情就想那些有的沒的了` → `去`, `那個畸變獸` → `哪個/哪頭畸變獸`, measure word drift `那隻蛻變獸` / `那隻白狼模樣蛻變獸` → `頭`). Converted `三寸` to metric (*ten centimeters*). Harmonized `Battle Formation`, `Transcendent Weapon`, `Purified Meat`, `Combat Form`, `Aberrant Beast`, `Metamorphosed Beast`, `High-Rank Knight`, `Mid-Rank Knight`, `Sis Territory`, `Malin Merchant Guild`, `Conrad`, `Knight Sven`, `Monte`, `Abe`, and `Ron`. Added idiom/colloquial tooltips for `數一數二`, `堂堂正正`, and `有的沒的`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 264 repairs: repaired author/IME typos (`御守於攻` → `寓守於攻` *defense through offense*, `超羅恩等人衝來` → `朝羅恩等人衝來` *charged toward Ron and the others*, `可能夠以此進行心理建設` → `能夠以此進行心理建設` *brace yourself for*, `之期羅恩在混亂之域時` → `之前` *earlier*, `對於外來物體的彷彿` → `防禦` *defense*) and TW variants (`想像` → `想象`, `藉助` → `借助`). Converted `一尺` to metric (*roughly thirty centimeters*). Harmonized `地球` → `Blue Star`, `Malin Merchant Guild`, `Territory Guard`, `Battle Formation`, `High-Rank Knight`, `Metamorphosed Beast`, `Domain of Chaos`, `Bing Dwen Dwen`, `Pollution Patterns`, `Monte`, `Igor`, and `Ron`. Added idiom tooltip for `寓守於攻`. Added term `力場能力` (*Force-Field Ability*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 265 repairs: repaired TW S2T artifacts/variants (`檢視其他同伴的情況` → `查看` *check on*, `剋星` → `克星` *bane*, `藉助` → `借助`) and author/IME typos (missing `的` in `佔據大勢[的]汙染秘紋`, `這時幾人中` → `這是幾人中` *Ned had fared the worst*, duplicated `人` in `和其他人幾人一樣` → `和其他幾人一樣`). Preserved genuine physics/modern metaphors (`質量` *mass*, `剛體` *rigid body*, `'full battery'` `滿格"電量"`). Stripped `【】` around `*Clairvoyance*` and `*Frost Body Protection*` (italicized). Harmonized `救世會` → `Church of World Salvation`, `Pollution Patterns`, `Transcendent Patterns`, `Body Patterns`, `True God`, `Lord of Radiance`, `Kingdom of Helius`, `Domain of Chaos`, `Chaos Faction`, `Transcendent Weapon`, `Life Energy`, `Ron`, `Monte`, `Igor`, and `Ned`. Kept `Ned` (`耐德`) gender-neutral (`Unspecified`). Added idiom tooltips for `格格不入`, `旁門左道`, and `全無一合之力`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 266 repairs: repaired TW S2T artifacts/variants (`彙報` 3× → `匯報` *report*, `幹看著` → `乾看著` *watch helplessly*, `療愈` → `療癒` *healing*, `檢視` → `查看` *check on*, `儘量` → `盡量` *as low as possible*, `咽` → `嚥` *swallow*) and author/IME typos (`昨晚這些` → `做完這些` *once he finished*, extra `下` in `這邊的情況下向上面彙報了`, duplicated `是` in `大概是是能致死的`, extra `了` in `徹底了沒了呼吸`). Stripped `【】` around `*Frost Body Protection*` (italicized). Harmonized `Formal Knight`, `Quasi-Knight`, `High-Rank Knight`, `Metamorphosed Beast`, `Lord of Radiance`, `Malin Merchant Guild`, `Sis Territory`, `Lord of Sis`, `Instructor Morris`, `Waynes`, `Monte`, `Ned`, `Theodore`, and `Ron`. Kept `Ned` (`耐德`), `Huck` (`哈克`), and the unnamed Quasi-Knights/Malin High-Rank Knight gender-neutral. Added idiom tooltips for `我不殺伯仁，伯仁卻因我而死` and `下血本`. Added deceased squad member `Huck` (`哈克`, sex `Unspecified`) to Section 1 with blank override and updated `Ned` (`耐德`) to deceased. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 267 repairs: repaired TW S2T artifacts/variants (`彆` → `別` *don't*, `訊息` 2× → `消息` *news*) and author/IME typos (`傷的很重` → `傷得很重`, `掉的淺一些` → `掉得淺一些`, `是知道什麼受傷了` → `是知道誰受傷了` *knew who was wounded*). Harmonized `Holy Light` (`聖光`), `Bishop Theodore` (`西奧多主教`), `Lord of Radiance` (`光輝之主`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Territory Guard` (`領地衛隊`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Metamorphosed Beast` (`蛻變獸`), `Monte`, `Ned`, `Huck`, `Igor`, `Abe`, and `Ron`. Added idiom tooltips for `貪多嚼不爛` and `面子上有些掛不住`. Added character `Oleg` (`奧列格`, sex `Male (he/him)`, confirmed by `讓他`, `他又將`, `他終究`) to Section 1 with blank override. Confirmed the unnamed wounded knight under the awning as male (`他這話絕非場面話`). No new locations, factions, spells, or ranks.
- Chapter 268 repairs: repaired TW S2T artifact (`訊息` → `消息` *news*) and author/IME typos (`剩下死人` → `剩下四人` *remaining four*, stray `水` in `收斂水聖光` → `收斂聖光`, `你傷的怎麼樣` → `傷得怎麼樣`, `還行繼續參加嗎` → `還想繼續參加嗎`, extra `了` in `還在接受了領主的`, duplicated `他` in `直到他現在他還不確定`, stray `也` in `也上面不知道什麼時候`, and `最危急緊密的連結` → `最為緊密的連結` *the closest bond*, matching raw Ch. 159 verbatim). Harmonized `Holy Light` (`聖光`), `Holy Light Enlightenment` (`聖光啟迪`), `True God` (`真神`), `Malin Merchant Guild` (`麥林商會`), `Bishop Theodore` (`西奧多主教`), `Priest Oleg` (`奧列格祭司`), `Quasi-Knights` (`準騎士`), `Monte`, `Igor`, `Abe`, `Gal`, `Ned`, `Huck`, and `Ron`. Kept `Gal` (`加爾`), `Ned` (`耐德`), and `Huck` (`哈克`) gender-neutral (including changing `seven-man` to `numbered seven`). Added idiom/slang tooltips for `兩點一線`, `寶相莊嚴`, and `嘴炮`. Added standalone YAML entry for `Theodore` (`西奧多`, sex `Male (he/him)`) to Section 1 with blank override. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 269 repairs: repaired TW S2T artifacts/variants (`聯絡` → `聯繫` *link/connection*, `連結` → `連接` *bond*, `唸誦` → `念誦` *intoning/chanting*) and author/IME typos (`於世界的連結` → `與世界的連結` *bond with the world*, `也是這一次這麼認真` → `也是第一次這麼認真` *first time thinking it over so seriously*, duplicated `他` in `他這個觀點他確實可以接受`, `在外面是一個營地` → `再外面是一個營地` *beyond them lay the camp*, missing `快` in `而是很[快]將其遣散` *swiftly dispersed it*). Harmonized `Holy Light` (`聖光`), `Holy Light Enlightenment` (`聖光啟迪`), `Lord of Radiance` (`光輝之主`), `Inheritance Ritual` (`傳承儀式`), `Territory Guard` (`領地衛隊`), `Aberrant Beasts` (`畸變獸`), `Ruins Forest` (`遺蹟森林`), `Gnarlwood Forest` (`虯木森林`), `Dreaming Forest` (`迷夢森林`), `Kingdom of Helius` (`赫琉斯王國`), `Six Nations of the Continent` (`大陸六國`), `Theodore`, and `Ron`. Added cultural/idiom/slang tooltips for `信則靈`, `腦袋上忍不住冒出三個問號`, `天人合一`, and `洗腦術`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 270 repairs: repaired TW S2T artifacts/variants (`連結` 3× → `連接` *link/bond*, `訊息` → `消息` *word/news*, `藉助` → `借助` *using/leveraging*) and author/IME typos (`一次性便與這個世界建立的連結` → `建立了連結` *forged a link*, `安穩的生活下去` → `地`, duplicated `就` in `近期就突然就決定的`, `這樣以來` → `這樣一來` *that makes*). Harmonized `救世會` → `Church of World Salvation`, `Holy Light` (`聖光`), `Order Faction` (`秩序陣營`), `True God` (`真神`), `Lord of Radiance` (`光輝之主`), `Kingdom Scholar` (`王國學者`), `Six Nations of the Continent` (`大陸六國`), `Empire of Oz` (`奧茲帝國`), `Kingdom of Helius` (`赫琉斯王國`), `Malin Merchant Guild` (`麥林商會`), `Great Knight` (`大騎士`), `Sis Territory` (`西斯領`), `Theodore`, and `Ron`. Stripped `【】` around `Apostle of the Holy Light` (`聖光使徒`). Added cultural/idiom/slang tooltips for `杯水車薪`, `上車`, `車門焊死`, `做大做強，再創輝煌`, `天塌下來也有個高的頂著`, and `苟延殘喘`. Added terms `聖光使徒` (*Apostle of the Holy Light*) and `聖光之道` (*Path of the Holy Light*) to Section 3. No new named characters, locations, factions, or sex reveals.
- Chapter 271 repairs: repaired TW S2T artifacts/variants (`藉著` → `借著` *riding the tailwind of*, `大機率` → `大概率` *almost certainly*, `連結` 3× → `連接` *link/bond*, `訊息` → `消息` *word/news*) and author/IME slips (`會被控制在赫琉斯王國掌控` → blended `被控制在……手中` / `被……掌控` *end up under the kingdom's control*, `眉頭皺得更近了` → `眉頭皺得更緊了` *knitted his brows even tighter*). Harmonized `古拉塔斯` (2×) → `Gustala`, `Great Eastern Expansion` (`東境大開拓`), `Six Nations of the Continent` (`大陸六國`), `Empire of Oz` (`奧茲帝國`), `Kingdom of Helius` (`赫琉斯王國`), `Great Knight` (`大騎士`), `Sis Territory` (`西斯領`), `Path of the Holy Light` (`聖光之道`), `Lord of Radiance` (`光輝之主`), `Apostle of the Holy Light` (`聖光使徒`), `Holy Light` (`聖光`), `Theodore`, and `Ron`. Added idiom/colloquial tooltips for `借著……的東風`, `本末倒置`, and `拉幫結派`. Preserved modern biology analogies (`fingerprints, voiceprints, or genes`) and Ch. 270 callback `"Holy Light shares"` (`聖光股份`). No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 272 repairs: repaired TW S2T artifacts/variants (`許可權` 15× → `權限` *permissions/authority*, `大機率` → `大概率` *most likely*, `連結` 2× → `連接` *bond/connection*, `第一優先順序` → `第一優先級` *top priority*) and author/IME slips (`先取消許可權在授予許可權的方式` → `再` *and then grant it again*, missing `是` in `也就[是]說`). Stripped `【】` around `Holy Light Mark` (`聖光印記`, plain Title Case matching `Symbiotic Mark`). Harmonized `Holy Light` (`聖光`), `Path of the Holy Light` (`聖光之道`), `Apostle of the Holy Light` (`聖光使徒`), `Lord of Radiance` (`光輝之主`), `Radiant Priests` (`光輝祭司`), `Kingdom of Helius` (`赫琉斯王國`), `Theodore`, and `Ron`. Aligned `Lord of Radiance` (`祂`) pronouns to `His` matching Ch. 268–270. Added idiom tooltips for `所託非人` and `一筆糊塗賬`. Preserved gaming/programmer metaphors (`mana bar`, `"Holy Light shares"` callback). Added term `聖光印記` (*Holy Light Mark*) to Section 3. No new named characters, locations, factions, or sex reveals.
- Chapter 273 repairs: repaired TW S2T artifacts/variants (`許可權` 8× → `權限` *permissions*, `連結` 9× → `連接` *bond*, `大機率` 2× → `大概率` *most likely*, `剷除` → `鏟除` *eradicate*, `西奧多隻思索片刻` → `西奧多只思索片刻` *only*) and author/IME slip (`用聖光許可權多少還定話語權` → `來定` *to decide*). Harmonized `地球上` → `Blue Star`, `救世會` → `Church of World Salvation`, `True God` (`正神`), `Lord of Radiance` (`光輝之主`, `He/Him/His` for `祂`), `Apostle of the Holy Light` (`聖光使徒`), `Path of the Holy Light` (`聖光之道`), `Path of Order` (`秩序之道`), `Holy Light Mark` (`聖光印記`), `Radiant Priests` (`光輝祭司`), `Kingdom of Helius` (`赫琉斯王國`), `Theodore`, and `Ron`. Added cultural/idiom/pop-culture tooltips for `新和聯勝`, `羽翼豐滿`, `散兵遊勇`, `黨性`, `我為世界立過功`, and `同志`. Added faction `Brotherhood of the Holy Light` (`聖光兄弟會`) to Section 2 (blank override) and term `聖光祭司` (*Holy Light Priest*) to Section 3. No new named characters or sex reveals.
- Chapter 274 repairs: repaired TW S2T artifacts/variants (`許可權` 3× → `權限` *permissions*, `授記物件` → `授記對象` *those he had bestowed power upon*, `儘快` → `盡快` *as fast as possible*, `連結` 3× → `連接` *link*) and author/IME slips (duplicated `獲得了獲得了` → `獲得了`, missing `被` in `很有可能已經[被]教會那邊關注到了`, homophone `去前線會和` → `會合` *link up at the front lines*). Converted corner emphasis quotes `「目光」` / `「看」` to `'gaze'` / `'looking'`. Harmonized `Lord of Radiance` (`光輝之主`, `He/Him/His` for `祂`), `Holy Light` (`聖光`), `Apostles of the Holy Light` (`聖光使徒`), `Path of the Holy Light` (`聖光之道`), `Path of Order` (`秩序之道`), `Brotherhood of the Holy Light` (`聖光兄弟會`), `Kingdom of Helius` (`赫琉斯王國`), `Theodore`, and `Ron`. Added idiom/colloquial tooltips for `家大業大`, `個體戶`, `夾縫中求生存`, and `杯弓蛇影`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 275 repairs: repaired TW S2T artifacts/variants (`瞭解` 2× → `了解` *understand/briefed*, `儘量` → `盡量` *as much as possible*, `儘快` → `盡快` *as fast as possible*, `機率` → `概率` *chances of survival*, `藉助` → `借助` *using/through*, `霧濛濛` → `霧蒙蒙` *hazy with mist*) and author/IME homophone (`那對準騎士` → `那隊準騎士` *that squad of Quasi-Knights*). Harmonized `Brotherhood of the Holy Light` (`聖光兄弟會`), `Church of the Lord of Radiance` (`光輝之主教會`), `Lord of Radiance` (`光輝之主`), `Holy Light` (`聖光`), `Radiant Maxim` (`箴言`), `Quartermaster's Office` (`軍需處`), `Ruins Forest` (`遺蹟森林`), `Domain of Chaos` (`混亂之域`), `Pollution Patterns` (`汙染秘紋`), `High-Rank Knight` (`高階騎士`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Knight Ron` (`羅恩騎士`), `Sis Territory` (`西斯領`), `Wastelanders` (`荒野之民`), `Monte's squad` (`蒙特小隊`), `Theodore`, and `Ron`. Kept the Quasi-Knight squad captain (`準騎士小隊的隊長`) gender-neutral. Added idiom tooltip for `萬金油句式`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 276 repairs: repaired TW S2T artifacts/variants (`計程車兵` → `的士兵` *soldiers*, `反應` → `反映` *reflected*, `區域性` → `局部` *localized*, `訊號` → `信號` *signal*, `藉助` → `借助` *using*, `大機率` 2× → `大概率` *almost certainly/probably*) and author/IME typos (duplicated `被被` → `被`, `較為精準的鎖定` → `地`). Harmonized `Domain of Chaos` (`混亂之域`), `Pollution Patterns` (`汙染秘紋`), `Territory Guard` (`領地衛隊`), `Sis Territory` (`西斯領`), `Malin Merchant Guild` (`麥林商會`), `Kingdom of Helius` (`赫琉斯王國`), `Evil Spirits` (`邪靈`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Knight Ron` (`羅恩騎士`), `Second Limit-Break` (`二次破限`), and `Ron`. Kept the Quasi-Knight squad captain gender-neutral. Added idiom tooltip for `驚鴻一瞥`. Added term `負壓氣旋 / 負壓漩渦` (*negative-pressure cyclone / negative-pressure vortex*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 277 repairs: repaired two classic `69shuba.tw` `計程車` splitting `的士` bugs (`出手計程車兵` → `出手的士兵`, `裝備完備計程車兵` → `裝備完備的士兵`), TW S2T artifacts/variants (`再製定` → `再制定` *build/formulate*, `逕自` → `徑自` *straight*, `大機率` 2× → `大概率` *almost certainly*, `儘量` → `盡量` *try to*), and author/IME typos (`參展` → `參戰` *march to war*, stray `那些` in `那些對面那人` → `而對面那人`, duplicated `此時此時` → `此時`, `看著靈活性` → `看這靈活性` *judging by that agility*, duplicated `就` in `他就應該就有所察覺`, missing `如此` in `也正因為[如此]`). Harmonized `古拉塔斯` → `Gustala`, `Gustala Swordsmanship Research Society` (`古拉塔斯劍術研究會`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Territory Guard` (`領地衛隊`), `Ruins Forest` (`遺蹟森林`), `Battle Formation` (`戰陣` / `戰鬥陣型`), `Evil-Warding Runes` (`退邪符文`), `Second Limit-Break` (`二次破限`), `Martial Tournament` (`比武大會`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `High-Rank Knight` (`高階騎士`), and `Ron`. Kept all unfamiliar enemy soldiers and Quasi-Knights gender-neutral. Added idiom/slang tooltips for `盜天機`, `開掛`, and `偷冷來一記狠的`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 278 repairs: repaired TW S2T artifacts/variants (`資訊` → `信息` *information*, `儘可能` → `盡可能`, `大機率` → `大概率` *almost certainly*, `憑藉` → `憑借`, `儲存` → `保存` *conserve*, `儘量` → `盡量`) and author/IME homophone (`霧氣功能` → `霧氣供能` *mist-powered*). Preserved genuine physics terms (`永動機` *perpetual motion machine*, `能量守恆` *conservation of energy*, `憑空做功` *do work out of thin air*). Stripped `【】` around `*Body-Refining Art*` (italicized) and kept `Pattern Program` plain Title Case; italicized `*Fire-Kindling Potion*`. Harmonized `古拉塔斯` → `Gustala`, `Ruins Forest` (`遺蹟森林`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Pollution Patterns` (`汙染秘紋`), `Transcendent Weapon` (`超凡武器`), `Transcendent Factor` (`超凡因子`), `Quasi-Knights` (`準騎士`), `Life Energy` (`生命能量`), `Holy Light` (`聖光`), `Theodore`, and `Ron`. Kept all enemy soldiers (including their captain) and Quasi-Knights gender-neutral. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 279 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`之前被斬殺掉計程車兵` → `之前被斬殺掉的士兵` *the soldier killed earlier*), TW S2T artifacts/variants (`許可權` → `權限` *permissions*, `連結` → `連接` *bond/link*, `塑膠` → `塑料` *plastic*, `剋星` → `克星` *bane*), and author/IME homophone typos (`永東士兵` → `永動士兵` *perpetual-motion soldiers*, `朝羅恩重來` → `朝羅恩衝來` *charged at Ron*, `接著身體的掩護` → `藉著/借著身體的掩護` *using his body as cover*, `在劍柄出` → `在劍柄處` *at the hilt*). Disambiguated raw L43's `這個剛復活的古拉塔斯士兵` as the next freshly resurrected soldier (distinct from `那失了劍的古拉塔斯士兵` in L45). Preserved modern metaphors (`太陽能機械` *solar-powered machine*, `放大鏡聚焦陽光灼燒塑膠` *magnifying glass focusing sunlight onto plastic*, `復活點` *spawn point*). Harmonized `古拉塔斯` → `Gustala`, `Holy Light` (`聖光`, neuter `it/its`), `Transcendent Weapon` (`超凡武器`), `Pollution Patterns` (`汙染秘紋`), `Quasi-Knight` (`準騎士`), `Knight Ron` (`羅恩騎士`), `Theodore` (`西奧多`), and `Ron`. Kept all unfamiliar Gustala soldiers neuter (`它們` / `it/its`) and unnamed Quasi-Knights gender-neutral. Added idiom/colloquial tooltips for `焦頭爛額`, `沒有一合之敵`, and `這幫孫子`. Added character `Owen` (`歐文`, sex `Male (he/him)`, confirmed by `他` in raw Ch. 279) to Section 1 with blank override. No new locations, factions, spells, or ranks.
- Chapter 280 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`破壞了武器裝備計程車兵` → `武器裝備的士兵`, `向地上計程車兵` → `地上的士兵`), TW S2T artifacts/variants (`儘管` → `盡管`, `大機率` 2× → `大概率` *almost certainly*, `資訊` 2× → `信息` *information*, `許可權` → `權限` *permissions*, `塑膠` → `塑料` *plastic*, `瞭解` → `了解`) and author/IME typos (stray `，。` after `給扯了下來`, `在其他士兵繼續嘗試` → `對其他士兵繼續嘗試`, `三個準騎士對一個準騎士` kept as written, `用聖光對方這傢伙` → `用聖光對付這傢伙` *using the Holy Light on it*, `怎麼可能還抱有` → `保持` *hold its original state*). Kept title `程式之外` as the genuine programmer term: *Beyond the Program*, matching `Pattern Program` (`秘紋程式`) and Ron's combat-puppet metaphor. Harmonized `古拉塔斯` → `Gustala`, `Holy Light` (`聖光`, neuter `it/its`), `Pollution Pattern negative-pressure vortex` (`汙染秘紋負壓漩渦`), `Quasi-Knight` (`準騎士`), `Formal Knight` (`正式騎士`), `Knight Ron` (`羅恩騎士`), `Owen`, and `Ron`. Kept all Gustala soldiers neuter and unnamed Quasi-Knights gender-neutral. Added idiom/slang tooltips for `飲恨當場`, `後發先至`, `十有八九`, and `宕機`. No new named characters, locations, factions, spells, ranks, or sex reveals; Owen (`歐文`) remains `Male (he/him)`.
- Chapter 281 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`頭顱計程車兵傀儡` → `頭顱的士兵傀儡` *soldier puppet reduced to just its head*), TW S2T artifacts/variants (`丟擲去` → `丟出去/拋出去` *tossed/threw*, `彙報` → `匯報` *report*, `許可權` 2× → `權限` *permissions*, `聯絡` → `聯繫` *link/connection*), and author/IME typos (`消磨拿詭異士兵` → `那` *that eerie soldier*, `還不知道了` → `嗎` rhetorical question, `在營地了` → `裡` *back at the camp*, `最多在加一些` → `再` *at most a few more*, `如果對人` → `敵人` *if the enemy*, `可以荒民` → `可是以荒民` *yet with the Wastelanders'*, missing `是` in `就已經[是]最初的四倍有餘`). Harmonized `Lord of Radiance` (`光輝之主`, `He/Him/His` for `祂`), `Holy Light` (`聖光`, neuter `it/its`), `Radiant Maxim` (`光輝箴言`), `Radiant Priest` (`光輝祭司`), `Pollution Pattern negative-pressure vortex` (`汙染秘紋負壓漩渦`), `Path of the Holy Light` (`聖光之道`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Knight Ron` (`羅恩騎士`), `Sis Territory` (`西斯領`), `Fort Sis` (`領主城堡`), `Territory Guard` (`領地衛隊`), `Wastelanders` (`荒野之民`/`荒民`), `Theodore`, and `Ron`. Kept unnamed Quasi-Knights gender-neutral and eerie soldiers neuter. Added idiom/slang tooltips for `超度`, `找補`, and `狼狽逃離`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 282 repairs: repaired TW S2T artifacts/variants (`許可權` 3× → `權限` *permissions*, `剋制` 2× → `克制` *counter*, `大機率` → `大概率` *almost certainly*, `儘快` → `盡快` *as fast as possible*) and author/IME typos (`只能維持有限的世界` → `有限的時間` *a limited amount of time*, duplicated `所謂` in `所謂這個世界內部所謂的災難、變故`, grammar slip `針對性的剋制` → `針對性地克制`). Harmonized `迷霧戰士` → `Mist Soldier`, `Holy Light` (`聖光`, neuter `it/its`), `Holy Light Enlightenment` (`聖光啟迪`), `Kingdom of Helius` (`赫琉斯王國`), `Domain of Chaos` (`混亂之域`), `Pollution Patterns` (`汙染秘紋`), `Transcendent Patterns` (`超凡秘紋`), `Wastelanders` (`荒野之民`), and `Ron`. Added idiom/colloquial/trope tooltips for `奪舍`, `小蝦米`, `冥冥之中自有天意`, `外功`, `內功`, and `不算業績`. Added `Middle-earth` (`中土世界`) to Section 2 (blank override) and terms `間域空間` (*Interstitial Space*) and `迷霧士兵 / 過去之影` (*Mist Soldiers / Shadows of the Past*) to Section 3. No new named characters, factions, spells, ranks, or sex reveals.
- Chapter 283 repairs: repaired TW S2T artifacts/variants (`資訊` → `信息` *information*, `瞭解` → `了解` *know/understand*, `儲存` 2× → `保存` *preserving strength*, `儘快` → `盡快` *as fast as possible*, `儘可能` 2× → `盡可能` *as much as possible*, `彙報` → `匯報` *report*) and author/IME typos (`受到的骨哨傳訊` → `收到的骨哨傳訊` *bone-whistle signal he had received*, `建的還有模有樣` → `建得` *well put together*). Harmonized `古拉塔斯` (2×) → `Gustala`, `Great Eastern Expansion` (`東境開拓`), `Mist Soldiers` (`迷霧士兵`), `Shadows of the Past` (`過去之影`), `Path of Order` (`秩序之道`), `Power of Order` (`秩序之力`), `Transcendent Weapon` (`超凡武器`), `Malin Merchant Guild` (`麥林商會`), `Gnarlwood Forest` (`虯木森林`), `Ruins Forest` (`遺蹟森林`), `Territory Guard` (`領地衛隊`), `Knight Sven` (`斯汶騎士`), `Waynes` (`韋恩斯`), `Conrad` (`康拉德`), `Owen` (`歐文`), and `Ron`. Added idiom/slang tooltips for `勢在必得`, `重整旗鼓`, `風雲之地`, `頭鐵`, `於公於私`, `一馬當先`, and `一合之敵`. Added `Garrison Squad 36` (`戍衛36隊`) to Section 2 (blank override). No new named characters, spells, ranks, or sex reveals.
- Chapter 284 repairs: repaired TW S2T artifacts/variants (`療愈` → `療癒` *healing*, `瞭解` → `了解` *know/understand*, `儘量` → `盡量` *do your best*) and author/IME typos (`剛剛和他通行的歐文` → `同行` *marched with him*, `羅恩這是才注意到` → `這時` *only then*, `你是不說` → `你就是不說` *even if you hadn't asked*, `他也不同擔心` → `不用` *didn't have to worry*, `願意叫自己用聖光之力治療` → `教` *willing to teach him*). Harmonized `Malin Merchant Guild` (`麥林商會`), `High-Rank Knight` (`高階騎士`), `Lord of Radiance` (`光輝之主`), `Holy Light` (`聖光`), `Gnarlwood Forest` (`虯木森林`), `Sis Territory` (`西斯領`), `Aberrant Beasts` (`畸變獸`), `Knight Sven` (`斯汶騎士`), `Waynes` (`韋恩斯`), `Owen` (`歐文`), `Theodore` (`西奧多`), and `Ron`. Added idiom/slang tooltips for `打小報告`, `托底`, `不倫不類`, `找補`, `雷打不動`, `拋到腦後`, and `吊著一口氣`. Added characters `Dragan` (`德拉甘`, sex `Male (he/him)`, confirmed by `中年男人`) and `Lucas` (`盧卡斯`, sex `Male (he/him)`, confirmed by `中年男人`) to Section 1 with blank overrides. No new locations, factions, spells, ranks, or sex reveals.
- Chapter 285 repairs: repaired TW S2T artifacts/variants (`瞭解` → `了解` *know/understand*, `療愈` → `療癒` *heal*, `藉助` → `借助` *with the help of*, `迴圈` → `循環` *cycle*) and author/IME typos (duplicated `讓` in `只要讓勉強讓對方不死` → `只要勉強讓對方不死`, `有多了幾分領悟` → `又多了幾分領悟` *gained a few more layers of insight*, `騎士道路的重點` → `終點` *culmination of the knightly path*). Preserved genuine CS term `遍歷` (*traverse*). Harmonized `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Life Seed` (`生命種子`), `Life Energy` (`生命能量`), `Holy Light` (`聖光`), `Territory Guard` (`領地衛隊`), `Kingdom of Helius` (`赫琉斯王國`), `Gnarlwood Forest` (`虯木森林`), `Shadows of the Past` (`過去之影`), `Monte's squad` (`蒙特小隊`), `Huck` (`哈克`), `Ned` (`耐德`), `Theodore` (`西奧多`), `Oleg` (`奧列格`), `Waynes` (`韋恩斯`), `Sven` (`斯汶`), `Lucas` (`盧卡斯`), and `Ron`. Added idiom tooltips for `爛成一鍋粥`, `頭皮都已經入土了`, and `這能找誰說理去`. Added divine art `聖療術` (*Holy Heal*) to Section 3. Confirmed the unnamed wounded Formal Knight in Ch. 285 as male (`他` in raw text) while keeping the two unnamed frontline soldiers gender-neutral. No new named characters, locations, factions, or ranks.
- Chapter 286 repairs: repaired TW S2T artifacts/variants (`療愈` 2× → `療癒` *healing/heal*, `連結` 2× → `連接` *bond/connection*, `點選` → `點下` automated IT S2T artifact for *pressed/started*, `許可權` 2× → `權限` *permissions*, `藉助` → `借助` *through/using*, `迴圈` 2× → `循環` *circulation*, `修複` → `修復` *repair*) and author/IME typos (`那邊鬆散` → `那般鬆散` *so diffuse/loose*, `一杯……定時炸彈` → `一顆……定時炸彈` *a ticking bomb*, `我點小傷` → `我這點小傷` *a minor injury like mine*). Preserved genuine programmer/modern metaphor `快捷方式` (*shortcut*). Harmonized `Formal Knight` (`正式騎士`), `Transcendent Weapon` (`超凡武器`), `Holy Light` (`聖光`), `Holy Light Mark` (`聖光印記`), `Martial Tournament` (`比武大會`), `Malin Merchant Guild` (`麥林商會`), `Knight Sven` (`斯汶騎士`), `Priest Lucas` (`盧卡斯祭司`), `Theodore` (`西奧多`), and `Ron`. Added idiom tooltip for `過猶不及`. Added divine art `聖化武器` (*Consecrate Weapon*) to Section 3. Confirmed the second unnamed Formal Knight (`武器主人`) as male (`他` in raw text) while keeping the first soldier gender-neutral. No new named characters, locations, factions, or ranks.
- Chapter 287 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`一旁等待計程車兵` → `一旁等待的士兵` *the waiting soldier beside him*, `失去加持計程車兵` → `前來/需要加持的士兵` *soldiers coming for blessings*), TW S2T artifacts/variants (`點選` → `點下` *tap*, `迴圈` 10× → `循環` *circulation/loop*, `儲存` → `保存` *preserve/retain*, `執行環境` 3× → `運行環境` *runtime environment*, preserved as Ron's programmer metaphor), and author/IME typos (`失去在超凡武器內部運動起來` → `使之/使其` *sent it moving inside the Transcendent Weapon*, `向羅恩一開始在來的路上那樣` → `像` *just as Ron had*, `最大限度的容納` → `地`, missing `上` in `實際[上]`, `表現得更加高效` → `表現得更加高興` *looked even more thrilled*). Harmonized `Transcendent Weapon` (`超凡武器`), `Holy Light` (`聖光`), `Holy Light Mark` (`聖光印記`), `Lord of Radiance` (`光輝之主`), `Territory Guard` (`領地衛隊`), `Priest Lucas` (`盧卡斯祭司`), `Sven` (`斯汶`), and `Ron`. Added idiom tooltip for `包打天下` and anime/ACG meme tooltip for `豈是如此不便之物`. Kept the waiting soldiers gender-neutral. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 288 repairs: repaired TW S2T artifacts/variants (`儘快` → `盡快` *as soon as possible*, `更復雜` → `更複雜` *more complex*, `迴圈` 7× → `循環` *circulation/loop*, `螢幕` → `屏幕` *screen*, `資訊` 3× → `信息` *data/information*, `反覆` → `反復` *repeatedly*) and harmonized author slip `地球上` (2×) → `Blue Star`. Preserved genuine modern/electronics metaphors (`高階迴路` *higher-tier circuit*, `啟用` *reactivate*, `隱藏電量` *hidden reserve power*, battery indicator). Harmonized `Mist Soldiers` (`迷霧士兵`), `Shadows of the Past` (`過去之影`), `Lord of Radiance` (`光輝之主`), `Holy Light` (`聖光`), `Holy Light Mark` (`聖光印記`), `Life Energy` (`生命能量`), `Knight Sven` (`斯汶騎士`), `Lucas` (`盧卡斯`), and `Ron`. Added idiom tooltips for `悍不畏死` and `十有八九`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 289 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`一旁等待計程車兵` → `一旁等待的士兵` *waiting soldier beside him*), TW S2T artifacts/variants (`反覆` → `反復` *repeatedly*, `迴圈` 5× → `循環` *circulation/loop*), and author/IME typos (`有限考慮` → `優先考慮` *prioritize*, count slip `接連兩次的失敗` after a third failed attempt → *string of failures*, `率先提到` → *asked... breaking the silence*). Harmonized `Holy Light` (`聖光`), `Priest Lucas` (`盧卡斯祭司`), and `Ron`. Kept unnamed soldiers gender-neutral. Added idiom tooltips for `行雲流水` and `因地制宜`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 290 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`聖化武器計程車兵` → `聖化武器的士兵` *soldiers stepping up for Consecrate Weapon*), TW S2T artifacts/variants (`許可權` 13× incl. title → `權限` *permissions*, `連結` 2× → `連接` *bond/link*, `迴圈` 3× → `循環` *loop*, `晶片` → `芯片` *microchips*, `儘可能` → `盡可能`, `儘快` → `盡快`, `訊息` → `消息` *word/news*), and author/IME typos (`聖光之力地量` → `的量`, `要是在加上` → `再` *and once... added*). Preserved genuine programmer/tech analogies (`wafer`/`microchips`, `pre-packaged application`). Italicized `*Consecrate Weapon*` and harmonized `world origin` (`世界本源`, matching Ch. 282), `Holy Light` (`聖光`), `Lord of Radiance` (`光輝之主`), `Church of the Lord of Radiance` (`光輝之主教會`), `Gnarlwood Forest` (`虯木森林`), `Knight Sven` (`斯汶騎士`), `Theodore`, `Lucas`, `Waynes`, `Dragan`, and `Ron`. Kept unnamed soldiers gender-neutral. Added idiom/slang tooltips for `百思不得其解`, `腦洞再大`, and `拖後腿`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 291 repairs: repaired TW S2T artifacts/variants (`儘快` → `盡快` *as quickly as possible*, `儲存` → `保存` *preserve*, `儘可能` 2× → `盡可能`, `許可權` 4× → `權限` *permissions*, `聯絡` → `聯繫` *linked*, `資訊` → `信息` *information*) and author/IME homophone typo (`提羅恩回答` → `替羅恩回答` *answered on Ron's behalf*). Harmonized `Transcendent Weapon` (`超凡武器`), `Holy Light` (`聖光`), `Malin Merchant Guild` (`麥林商會`), `Newly Promoted Knight` (`新晉騎士`), `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Metamorphosed Beast` (`蛻變獸`), `Mist World` (`迷霧世界`), `Interstitial Space` (`間域`), `Domain of Chaos` (`混亂之域`), `Path of the Holy Light` (`聖光之道`), `Mist Soldiers` (`迷霧士兵`), `Church of World Salvation` (`救世會`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Waynes`, `Sven`, `Dragan`, `Conrad`, `Lucas`, and `Ron`. Added idiom/colloquial tooltips for `拿捏`, `拍拍屁股`, `恨鐵不成鋼`, `透個底`, `水太深`, and `拿無知當無畏`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 292 repairs: repaired TW S2T artifacts/variants (`迴圈` 2× → `循環` *loop*, `點選` 2× → `點下` *taps*, `憑藉` → `憑借` *relying on*, `儲存` → `保存` *kept in reserve*, `許可權` 5× → `權限` *permissions*, `全乾了` → `全干了` *hogged all the work*) and author/IME typos (`加持為手上的武器` → `加持完` *finished blessing*, `沒有便困難` → `沒有變困難` *didn't grow any harder*, stray `?` in `徹底擊殺他們？` → `.`, missing `不` in `暫時還用到我們` → `暫時還用不到我們` *wouldn't need us just yet*, `被讓他們閒著` → `別讓他們閒著` *don't let them sit idle*). Harmonized `Dragon-Roar Secret Sword` (`龍嘯秘劍`, plain Title Case), `*Consecrate Weapon*` (`聖化武器`), `Transcendent Weapon` (`超凡武器`), `High-Rank Knight` (`高階騎士`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Mist Soldier` (`迷霧士兵`), `Pollution Patterns` (`汙染秘紋`), `Holy Light` (`聖光`), `Lord of Radiance` (`光輝之主`), `Malin Merchant Guild` (`麥林商會`), `Lord of Sis` (`西斯領主`), `Waynes`, `Dragan`, `Lucas`, `Sven`, and `Ron`. Kept Dragan's fellow High-Rank Knight (`他那個高階騎士同伴`, where `他` refers to Dragan) and the three missing companions gender-neutral. Added idiom/pun tooltips for `一合之敵`, `功德無量機`, and `大義凜然`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 293 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`我計程車兵` → `我的士兵` *my soldiers*, `輪換出去計程車兵` → `輪換出去的士兵` *soldiers rotating back out*, `激勵出來計程車氣` → `激勵出來的士氣` *morale whipped up like that*, `武器充能計程車兵` → `武器充能的士兵` *soldiers stepping up to have their weapons blessed and recharged*), TW S2T artifacts/variants (`彙報` → `匯報` *report*, `儘管` → `盡管` *even with*, `一箇` → `一個`, `儘量` → `盡量` *as best you can*, `療愈` → `療癒` *healing*), and author/IME typos (`保持的` → `保持得`, missing `是` in `我的意思[是]`, `楞了一下` → `愣了一下` *blinked*, `等下又士兵` → `等下有士兵` *when soldiers come by*). Harmonized `中階騎士` → `Mid-Rank Knight` (`中級騎士`), `迷霧戰士` → `Mist Soldiers`, `*Body-Refining Art*` (`煉體術`), `Pattern Program` (`秘紋程式`), `Life Energy` (`生命能量`), `Holy Light` (`聖光`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Territory Guard` (`領地衛隊`), `Lord of Sis` (`西斯領主`), `Waynes`, `Dragan`, `Lucas`, `Sven`, and `Ron`. Kept the two unnamed soldiers gender-neutral. Added idiom/slang tooltips for `划水` and `紙上談兵`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 294 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`戰鬥計程車兵們` → `戰鬥的士兵們` *soldiers still fighting*, `前來充能計程車兵` 2× → `前來充能的士兵` *soldiers coming in to recharge*), TW S2T artifacts/variants (`聖光許可權` → `聖光權限` *Holy Light permissions*, `儘管` 3× → `盡管`, `想像` → `想象`), and author/IME typo (duplicated `在` in `正在坐在地上` → `正坐在地上`). Harmonized `中階騎士` → `Mid-Rank Knight` (`中級騎士`), `Apostle of the Holy Light` (`聖光使徒`, stripped `【】`), `High-Rank Knight` (`高階騎士`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Holy Light` (`聖光`), `Sis Territory` (`西斯領`), `Waynes`, `Sven`, `Conrad`, `Dragan`, `Lucas`, and `Ron`. Kept Sven's unnamed squad members and soldiers gender-neutral. Added slang tooltips for `刷單` and `完成業績`. Added term `聖光感知` (*Holy Light perception*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 295 repairs: repaired TW S2T artifacts/variants (`連結` → `連接` *bond/link*, `聯絡` → `聯繫` *contact*, `大機率` → `大概率` *almost certainly*, `藉著` / `藉由` → `借著` / `借由`) and author/IME typos (`可以從來沒聽說過` → `可是從來沒聽說過` *yet he had never heard of*, `暗的相當平均` → `暗得相當平均` *dimmed evenly*, `平靜地差` → `平均地差` *wore down steadily and uniformly*). Preserved genuine CS/math metaphor `引數` (*parameter*). Harmonized `迷霧戰士` → `Mist Soldiers`, `同心指環` → `Unison Ring`, `巫師遺寶` → `Wizard Relic`, `汙染秘紋負壓漩渦` → `Pollution Pattern negative-pressure vortices`, `*Consecrate Weapon*` (`聖化武器`), `Transcendent Weapons` (`超凡武器`), `Formal Knight` (`正式騎士`), `Quasi-Knight` (`準騎士`), `Holy Light` (`聖光`), `Holy Light perception` (`聖光感知`), `Waynes`, `Sven`, `Lucas`, `Conrad`, and `Ron`. Converted Ron's five silent meditation quotes to direct 1st-person inner monologue `[...]`. Added idiom tooltip for `頓悟天機`. Added terms `世界之力` (*Power of the World*) and `聖光法師` (*Holy Light Mage*) to Section 3 (stripped `【】`). No new named characters, locations, factions, or sex reveals.
- Chapter 296 repairs: repaired TW S2T artifacts/variants (`大機率` 2× → `大概率` *most likely*, `迴圈` 14× → `循環` *cycle/circulation/loop*, `儲存` → `保存` *preserve/maintain*, `物件` → `對象` *target*, `儘可能` → `盡可能` *as much as possible*, `除錯` 2× → `調試` *tuning/adjusting*, `瞭解` → `了解` *understanding*) and author/IME typos (`最大限度的` → `最大限度地`, `生命生命迴圈` → `生命能量循環` *Life Energy cycle*, extra `的` in `在這個的基礎上` → `在這個基礎上`, `要是在加上` → `要是再加上`, missing verb in `兩件事一件件[來]就可以了`, `手中之中` → `手中` *in his hands*, `其中其中形態` → `其中一種形態` *one of its forms*). Preserved genuine ML/CS metaphors (`過擬合` *overfitted*, `引數` *parameters*, `泛用性` *generalizability*) and `Pattern Program` (`秘紋程式`). Italicized `*Body-Refining Art*` (`煉體術`), `*Consecrate Weapon*` (`聖化武器`), and `*Holy Light Blessing*` (`聖光祝福`, stripped `【】`). Harmonized `Apostle of the Holy Light` (`聖光使徒`), `Holy Light perception` (`聖光感知`), `Life Energy` (`生命能量`), `Holy Light` (`聖光`), `Theodore`, `Lucas`, and `Ron`. Added idiom/colloquial tooltips for `確實有說法`, `並非一日之功`, and `簡單粗暴`. Added divine art `聖光祝福` (*Holy Light Blessing*) to Section 3. No new named characters, locations, factions, or sex reveals.
- Chapter 297 repairs: repaired TW S2T artifacts/variants (`迴圈` 4× → `循環` *circulation/loop*, `開啟` → `打開` *opened his hand*) and author/IME typos (missing `他` in `正朝著[他]投來詢問的目光`, `被束縛著生命能量迴圈路徑中` → `被束縛在生命能量循環路徑中` *bound along the circulation path*, `差距不到` → `察覺不到` *could no longer detect*, `說的沒錯` → `說得沒錯`, `之期` → `之前` *earlier*). Harmonized `聖光視角` → `Holy Light perception` (`聖光感知`), `*Consecrate Weapon*` (`聖化武器`), `*Holy Light Blessing*` / `*Blessing*` (`聖光祝福` / `祝福`), `Wrath of the World` (`世界之怒`, plain Title Case), `Holy Light Mark` (`聖光印記`), `Lord of Radiance` (`光輝之主`), `Pollution Patterns` (`汙染秘紋`), `Life Energy` (`生命能量`), `Instructor Morris` (`莫里斯教官`), `Theodore`, `Lucas`, `Sven`, and `Ron`. Kept Sven's unnamed squadmates gender-neutral. Added cultural tooltip for `灌頂`. Converted Sven's three silent reactions to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, or sex reveals.
- Chapter 298 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`戰鬥計程車兵們` → `戰鬥的士兵們` *soldiers locked in fierce combat*), TW S2T artifacts/variants (`訊息` → `消息` *word/news*, `連結` 3× → `連接` *bond/link*, `迴圈` → `循環` *loop*, `儲存` → `保存` *store*, `許可權` 8× → `權限` *permissions*, `點選` → `點擊` *click*, preserved as Ron's UI metaphor, `瞭解` → `了解` *understanding*), and author/IME typos (`持續向聖印關注聖光之力` → `灌注` *pouring/channeling*, `或許根據各種情況臨時改換` → `或者` *or swap them out*, `不再需要在為` → `不再需要為` *no longer need to*). Harmonized `地球上` → `Blue Star`, `*Consecrate Weapon*` (`聖化武器`), `*Blessing*` (`祝福神術`), `*Mass Blessing*` (`群體祝福`, stripped `【】`), `Apostle of the Holy Light` (`聖光使徒`), `Church of the Lord of Radiance` (`光輝之主教會`), `Kingdom of Helius` (`赫琉斯王國`), `Great Knight` (`大騎士`), `Holy Light` (`聖光`), `Holy Light perception` (`聖光感知`), `world origin` (`世界本源`), `Theodore`, `Sven`, and `Ron`. Kept Sven's squadmates and frontline soldiers gender-neutral. Added idiom/slang tooltips for `白瞎`, `業務員`, `收割業績`, and `迴光返照`. Converted Ron's two silent self-questions to direct 1st-person inner monologue `[...]`. Added term `聖印` (*Sacred Seal*) to Section 3 as the broader/formal class encompassing `聖光印記` (*Holy Light Mark*) and fixed-sequence casting shortcuts. No new named characters, locations, factions, or sex reveals.
- Chapter 299 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`休息計程車兵` → `休息的士兵` *soldiers who should have been resting inside the camp*), TW S2T artifacts/variants (`迴圈` → `循環` *circulating*, `臺詞` → `台詞` *speeches*, `反覆` → `反復` *repeatedly*, `彙報` → `匯報` *reporting*, `訊息` → `消息` *news/word*, `籤` → `簽` *sign*), and author/IME typos (`第一士兵` → `第一個士兵` *the first soldier*, `偶有進動` → `偶有進攻` *pressing forward on the offensive*, `時期獲得` → `使其獲得` *give it*, `變形覆蓋全場` → `變相覆蓋全場` *effectively blanketing the whole battlefield*, `消耗很好` → `消耗很小` *its cost is very small*, `一齣一句` → `一字一句` *word by word through clenched teeth*, `沒有在帶人` → `沒有再帶人` *didn't lead anyone out*, `一般向西斯領` → `一般像西斯領` *like Sis Territory*, `真的回來嗎` → `真的會來嗎` *really come*). Harmonized `地球上` → `Blue Star`, `救世會` → `Church of World Salvation`, `*Holy Light Blessing*` (`聖光祝福`), `*Mass Blessing*` (`群體祝福`), `Sacred Seal` (`聖印`), `Mist Soldiers` (`迷霧士兵`), `Newly Promoted Knight` (`新晉騎士`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Aberrant Beast Invasion` (`畸變獸入侵`), `Territory Guard` (`領地衛隊`), `Malin Merchant Guild` (`麥林商會`), `Kingdom of Helius` (`赫琉斯王國`), `Empire of Oz` (`奧茲帝國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Instructor Morris` (`莫里斯教官`), `Conrad`, `Waynes`, `Sven`, and `Ron`. Converted `幾千里` to metric (*over a thousand kilometers*). Added idiom/slang tooltips for `質量不夠數量來湊`, `演都不演了`, and `跑路`. Converted Ron's silent questions and deductions to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 300 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`範圍內計程車兵們` → `範圍內的士兵們` *soldiers inside the field's reach*, `休息計程車兵` → `休息的士兵` *soldiers who should have been resting on rotation*), TW S2T artifacts/variants (`連線` → `連接` *link*, `許可權` 2× → `權限` *permissions*, `揹著` → `背著` *carried on a back*, `迴圈` 9× → `循環` *circulation/loop*, `想像` → `想象` *imagine*), and author/IME typos (`腹部確實了很大一片組織` → `缺失` *missing a huge swath of tissue*, stray `是` in `從奧拓此刻是已經跳動得極為緩慢的心臟開始` → `此刻已經`, `幸運地是` → `幸運的是` *fortunately*). Harmonized character name drift `奧托` (1×) / `奧拓` (8×) → `Otto`. Harmonized `*Mass Blessing*` (`群體祝福`), `*Consecrate Weapon*` (`聖化武器`), `Sacred Seal` (`聖印`), `Holy Light perception` (`聖光感知`), `Mist Soldiers` (`迷霧士兵`), `Metamorphosed Beast` (`蛻變獸`), `Battle Formation` (`戰陣`), `Formal Knight` (`正式騎士`), `High-Rank Knight` (`高階騎士`), `Life Energy` (`生命能量`), `Malin Merchant Guild` (`麥林商會`), `Territory Guard` (`領地衛隊`), `Waynes`, `Dragan`, `Lucas`, `Sven`, and `Ron`. Added idiom/slang tooltips for `十死無生`, `刷業績`, and `一體兩面`. Added character `Otto` (`奧托 / 奧拓`, sex `Male (he/him)`, confirmed by `他` in raw Ch. 300) to Section 1 with blank override. No new locations, factions, spells, or ranks.
- Chapter 301 repairs: repaired TW S2T artifacts/variants (`療愈` → `療癒` *healing*, `訊息` → `消息` *word/news*, `臺階` → `台階` *tiers*, `揹負` → `背負` *carried on someone's back*, `而不是隻能` → `而不是只能`) and author/IME typos (`興趣` → `興起` *begun to rise*, `首創面` → `受創面` *wounded area*, `修養` 2× → `休養` *recuperation*, extra `可以` in `你確定可以奧拓脖子上的傷可以完全恢復嗎`, `德拉甘河奧拓` → `德拉甘和奧托` *Dragan and Otto*, `使了個顏色` → `使了個眼色` *shot a subtle glance*, `憑心而論` → `平心而論` *to be completely honest*, `毫不心理負擔地` → `毫無心理負擔地` *without the slightest guilt*). Harmonized character name drift `奧拓` (6×) / `奧托` (5×) → `Otto`. Harmonized `Holy Light` (`聖光`), `Lord of Radiance` (`光輝之主`, capitalized `His`), `Radiant Priest` (`光輝祭司`), `Apostle of the Holy Light` (`聖光使徒`), `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Metamorphosed Beast` (`蛻變獸`), `Royal Capital` (`王都`), `Dragan`, `Otto`, `Lucas`, `Sven`, and `Ron`. Kept the other three unnamed High-Rank Knights gender-neutral. Added idiom/slang tooltips for `碾壓` and `另眼相看`. Added term `生命力場` (*Life Force Field*) to Section 3. No new named characters, locations, factions, spells, or sex reveals.
- Chapter 302 repairs: repaired TW S2T artifacts/variants (`迴圈` 3× → `循環` *circulation/loop*, `訊息` 2× → `消息` *news/word*, `儘快` 2× → `盡快` *as soon as possible*, `儲存自己` → `保存自己` *preserving themselves*, `想像` → `想象` *imagine*, `反覆` 2× → `反復` *repeatedly*) and author/IME typos (`修養之地` → `休養之地` *place to recuperate*, `應了一聲吼` → `應了一聲後` *after acknowledging*, `他本身就是群體加持` → `它本身` *the spell itself*). Preserved genuine `支援` (*reinforcements*). Harmonized `*Holy Light Blessing*` (`聖光祝福`), `*Mass Blessing*` (`群體祝福`), `*Consecrate Weapon*` (`聖化武器`), `Sacred Seal` (`聖印`), `Life Energy` (`生命能量`), `Holy Light` (`聖光`), `Mist Soldiers` (`迷霧士兵`), `Aberrant Beasts` (`畸變獸`), `Metamorphosed Beasts` (`蛻變獸`), `High-Rank Knight` (`高階騎士`), `Mid-Rank Knight` (`中階騎士`), `Transcendent Weapons` (`超凡武器`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Dragan`, `Otto`, `Sven`, `Waynes`, and `Ron`. Kept Dragan's three unnamed High-Rank Knight companions and the five unnamed Mid-Rank Knights gender-neutral. Added idiom tooltip for `迴光返照`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 303 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`周圍計程車兵` → `周圍的士兵` *soldiers around them*, `區域內計程車兵` → `區域內的士兵` *soldiers inside this zone*, `這時計程車兵們` → `這時的士兵們` *the soldiers' eyes*), TW S2T artifacts/variants (`資訊` → `信息` *information*, `迴圈` → `循環` *circulating*, `開啟聖印` → `打開聖印` *activated his Sacred Seal*, `十幾分鍾` → `十幾分鐘`), and author/IME homophone typos (`持續關注聖光之力` → `持續灌注聖光之力` *poured Holy Light steadily into it*, echoing Ch. 298; `依然沒有` → `已然沒有` *no longer held*; `不是再用這樣的方式` → `在用` *wasn't doing this to*). Harmonized `Sacred Seal` (`聖印`), `*Mass Blessing*` (`群體祝福`), `*Consecrate Weapon*` (`聖化武器`), `Holy Light` (`聖光`), `Mist Soldiers` (`迷霧士兵`), `Quasi-Knight` (`準騎士`), `High-Rank` (`高階`), `Pattern Program` (`秘紋程式`), `Life Energy` (`生命能量`), `Dragon-Roar Secret Sword` (`龍嘯秘劍`, plain Title Case), `Dragon-Roar Force` (`龍嘯之力`, plain Title Case), `Transcendent Weapon` (`超凡武器`), `Mental Unified Force Progress` (`精神合力進度`), `Sven`, `Lucas`, `Waynes`, and `Ron`. Kept unnamed soldiers and Quasi-Knights gender-neutral. Added idiom/slang tooltips for `肝腦塗地`, `千古艱難惟一死`, `開掛手段`, `自家人知道自家事`, `念頭通達`, and `手搓的屬性面板`. Added `意志-勇氣` (*Will – Courage*) to Section 3. No new named characters, locations, factions, or sex reveals.
- Chapter 304 repairs: repaired TW S2T artifacts/variants (`剋制` 2× incl. heading → `克制` *restraining*, `大機率` 2× → `大概率` *very likely / almost certainly*, `例項` → `實例` *concrete example*, `殺傷資料` → `殺傷數據` *kill count*), and author/IME typos (`激動隊伍` → `機動隊伍` *mobile squad*, `做一個勇氣的人` → `有勇氣的人` *a person of courage*). Preserved genuine programmer/engineering term `冗餘` (*buffer / redundancy*). Harmonized `Dragon-Roar Secret Sword` (`龍嘯秘劍`, plain Title Case), `Dragon-Roar Force` (`龍嘯之力`, plain Title Case), `Transcendent Weapon` (`超凡武器`), `Life Energy` (`生命能量`), `Mist Soldiers` (`迷霧士兵`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Mental Unified Force` (`精神合力`), `Conrad`, `Sven`, and `Ron`. Kept unnamed Mist Soldiers (`it/its`) and human knights gender-neutral. Added idiom tooltips for `擦著就傷，碰著就死`, `用到刀刃上`, `排除異己`, `乾脆利落`, and `心無旁騖`. Converted Ron's silent self-question to direct 1st-person inner monologue `[...]`. Added `集眾之路` (*Path of Gathering the Masses*) to Section 3. No new named characters, locations, factions, spells, or sex reveals.
- Chapter 305 repairs: repaired TW S2T artifacts/variants (`資料化` → `數據化` *turn into data*, `瞭解` → `了解` *understand*, `大機率` 2× / `機率` 2× → `大概率` / `概率` *very likely / most likely / solid chance / no small chance*, `飛昇` → `飛升` *ascended*, `剋制` 2× → `克制` *restraining*, `磨鍊` 6× → `磨煉` *tempering*) and author/IME typo (`明心見性搬的感悟` → `明心見性般的感悟` *like an epiphany of seeing one's true nature*). Preserved genuine programmer/IT metaphor `作業系統` (*operating system*). Harmonized Attribute Panel terms (`Vessel Ron`, `Transcendent Level`, `Breathing Method Sync Progress`, `Life Energy`, `Physical Enhancement`, `Second Limit-Break Body`, `Bloodline Awakening`, `Unified Body Force Progress`, `Life Seed`, `Mental Unified Force Progress`, `Pollution Pattern Capacity Limit`, `Total Pollution Patterns`, `Daily New Pollution Patterns`, `Pollution Pattern Ratio`, `Sacred Maxim`, `Pattern Programs`, `Programs Pending Organization`), italicized techniques (`*Transcendent Body-Refining Art*`, `*Comprehensive Body-Refining Art*`, `*Fire-Concealing Method*`, `*Frost Body Protection*`, `*Frost Breathing Method*`, `*Quasi-Rigid Body Secret Art*`, `*Blessing*`), and kept `Dragon-Roar Secret Sword` plain Title Case. Added idiom/slang tooltips for `明心見性`, `小萌新`, `一蹴而就`, and `走邪道`. Converted Ron's silent rhetorical thought to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 306 repairs: repaired TW S2T artifacts/variants (`訊息` 2× → `消息` *news/word*, `許可權` → `權限` *permissions*), and author/IME typos (`堅定的拒絕了` → `堅定地拒絕了`, duplicated `就` in `就能就將`, `有一次為祝福充能` → `又一次`, `混在著` → `混雜著`, `組織了域外力量` → `阻止了`, `擴招到非常大的區域` → `擴張到非常大的區域`). Rendered `“刷——”` as italicized sound effect `*Swoosh—*`. Harmonized `Mist Soldiers` (`迷霧士兵`), `Territory Guard` (`領地衛隊`), `*Blessing*` (`祝福`), `*Mass Blessing*` (`群體祝福`), `*Holy Light Blessing*` (`聖光祝福`), `Sacred Seal` (`聖印`), `Holy Light` (`聖光`), `Holy Light permissions` (`聖光權限`), `Aberrant Beasts` (`畸變獸`), `Metamorphosed Beasts` (`蛻變獸`), `Wastelanders` (`荒野之民`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Battle Formation` (`戰陣`), `Interstitial Space` (`間域`), `Mist World` (`迷霧世界`), `Continent of Middle-earth` (`中土大陸`), `Kingdom of Helius` (`赫琉斯王國`), `Priest Lucas` (`盧卡斯祭司`), `Sven`, `Waynes`, `Dragan`, `Otto`, and `Ron`. Kept unnamed Formal Knights, Quasi-Knights, soldiers, and Dragan's accompanying knights gender-neutral. Added idiom tooltips for `事不可為` and `僵而不死`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 307 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`力竭計程車兵` → `力竭的士兵` *exhausted soldiers*), TW S2T variants (`反覆` → `反復`, `遍佈` → `遍布`, `當做` → `當作`), and author/IME typos (`在這個問題是` → `在這個問題上` *on this issue*, `做好的東西` → `最好的東西` *the very best thing*, `這麼金幣` → `這枚金幣` *this coin*, `那麼圖案模糊的金幣` → `那枚圖案模糊的金幣` *that blurred coin*, `不太方面` → `不太方便` *wouldn't be very convenient*, extra `這` in `可這這麼做` → `可這麼做`). Harmonized `Six Nations of the Continent` (`大陸六國`), `Kingdom of Helius` (`赫琉斯王國`), `Empire of Oz` (`奧茲帝國`), `Church of World Salvation` (`救世會`), `Wastelander Prince Rebellion` (`荒民王子之亂`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Territory Guard` (`領地衛隊`), `Order Beacon` (`秩序信標`), `Kingdom Gold Coins` (`王國金幣`), `Pollution Patterns` (`汙染秘紋`), `Power of Order` (`秩序之力`), `Aberrant Beasts` (`畸變獸`), `Metamorphosed Beasts` (`蛻變獸`), `Mist Soldiers` (`迷霧士兵`), `Wastelanders` (`荒野之民`), `High-Rank Knights` (`高階騎士`), `Mid-Rank Knights` (`中階騎士`), `Junior Knight` (`初階騎士`), `*Blessing*` (`祝福`), `*Holy Light Blessing*` (`聖光祝福`), `Dragan`, `Conrad`, `Sven`, `Waynes`, and `Ron`. Kept Dragan's remaining High-Rank Knight, two departing companions, the five Mid-Rank Knights, and unnamed soldiers gender-neutral. Added idiom tooltips for `恨到了骨子裡`, `顧全大局`, and `身先士卒`. Converted Ron's final muttered/thought question (`到底應該怎麼做呢？` with mental verb `思索著`) into direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 308 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`為仍在戰鬥計程車兵們` → `為仍在戰鬥的士兵們` *the soldiers still fighting*, `力盡失去意識計程車兵` → `力盡失去意識的士兵` *exhausted soldiers who had blacked out*), TW S2T artifacts/variants (`訊號` → `信號` *warning signal*, `迴歸` 4× → `回歸` *return*, `滿溢位去` → `滿溢出去` IT-term S2T artifact *overflowing outward*), and author/IME typos (`已經不在參與戰鬥` → `已經不再參與戰鬥` *no longer joined the fighting*, blended verb `將讓意識迴歸` → `讓意識回歸` *forcing his consciousness back*, `每日休息室` → `每日休息時` *during his daily rest*). Preserved genuine programmer/tech metaphors (`分機` *extensions*, `手搓面板` *hand-built Attribute Panel*, `休眠` *dormant*). Harmonized single quotes `'Ron'` for vessel references (`"羅恩"`), `*Blessing*` (`祝福`), `Apostle of the Holy Light` (`聖光使徒`), `Domain of Chaos` (`混亂之域`), `Mental Unified Force Progress` (`精神合力進度`), `Life Seed` (`生命種子`), `Formal Knight` (`正式騎士`), `High-Rank Knight` (`高階騎士`), `Mid-Rank Knight` (`中階騎士`), `Malin Merchant Guild` (`麥林商會`), `Holy Light` (`聖光`), `Sven`, and `Ron`. Kept Sven's companion, the High-Rank Knight in camp, and unnamed soldiers gender-neutral. Added idiom/slang tooltips for `寸步不離`, `邪道`, `康莊大道`, `分機`, and `手搓面板`. Converted Ron's rhetorical self-questions into direct 1st-person inner monologue `[...]`. Added term `分機` (*extension*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 309 repairs: repaired TW IT S2T artifacts (`多執行緒` / `執行緒` 5× incl. heading → `多線程` / `線程`, rendered as genuine programmer terms *Multithreading*, *dual-threading*, *threads*; `溢位` 3× → `溢出` *overflowing*; `迴圈` → `循環` *loop*; `聯絡` → `聯繫` *link/connection*) and author/IME typos (`各項同性` 2× → `各向同性` *isotropic*, `凹糟` → `凹槽` *groove/channel*, `給予厚望` → `寄予厚望` *pinned high hopes on*, `秩序體系之後的力量` → `背後的力量` *strength behind that entire system*). Harmonized single quotes `'Ron'` and `'I'` for vessel vs. true-form perspectives, `*Blessing*` (`祝福神術`), `Dragon-Roar Force` (`龍嘯之力`, plain Title Case), `Life Energy` (`生命能量`), `Bloodline Technique` (`血脈秘法`), `Arcane Patterns` (`秘紋`), `Transcendent Power` (`超凡之力`), `Path of Knighthood` (`騎士道路`), `Formal Knight`, `High-Rank`, `Great Knight`, `Kingdom of Helius` (`赫琉斯王國`), `Order of Helius` (`赫琉斯王國的秩序之道`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Dragan`, `Waynes`, and `Ron`. Added idiom tooltips for `造勢邀名`, `走投無路`, `難如登天`, `穿小鞋`, `大義、名分`, `三瓜倆棗`, `一心二用`, and `顧此失彼`. Added term `永動恢復` (*Perpetual Recovery*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 310 repairs: repaired TW S2T artifacts/variants (`全域性` → `全局` *Global Perspective*, `溢位` → `溢出` *overflowing*, `瞭解` → `了解` *understanding*, `大機率` → `大概率` *most likely*, `資料` → `數據` *figure/metric*, `輔助智慧系統` → harmonized to `Intelligent Assistance System`) and author/IME typos (duplicated `在` in `直至在意識在被動情況下` → `直至意識在被動情況下`, `也就是說完的【境界】` → `所謂的` *what one might call a realm*, `稍作調戲` → `稍作調息` *regulate his breathing*). Preserved genuine CS/math term `引數` (*parameter*) and `即時` (*in real time*). Harmonized `地球` → *the globe* (idiomatic), single quotes `'Ron'` for vessel reference, `Attribute Panel` (`屬性面板`), `Life Seed` (`生命種子`), `Formal Knight`, `Quasi-Knight`, `Mid-Rank Knight`, `High-Rank Knight`, `First Limit-Break Body`, `Second Limit-Break Body`, `Bloodline Ability`, `Transcendent Weapon`, `Kingdom of Helius`, and `Ron`. Added idiom/slang tooltips for `當局者迷`, `南轅北轍`, `一蹴而就`, and `逆天`. Added term `真·全局視角` (*True Global Perspective*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 311 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`正在戰鬥計程車兵們` → `正在戰鬥的士兵們` *the soldiers locked in combat*), TW S2T artifacts/variants (`大機率` 2× → `大概率` *good chance / almost certainly*, `瞭解` → `了解` *know*, `執行緒` → `線程`, preserved as genuine programmer term *execution thread*, `不斷回覆` → `不斷恢復` *climbed right back up / recovering*), and author/IME typo (`看楞了` → `看愣了` *left... completely stunned*). Harmonized `Life Seed` (`生命種子`), `Formal Knight`, `High-Rank Knight`, `Mid-Rank Knight`, `Newly Promoted Knight` (`新晉騎士`), `Sis Territory` (`西斯領`), `*Strategic Swordplay*` (`奕劍術`), `Dragon-Roar Secret Sword` (`龍嘯秘劍`, plain Title Case), `Malin Merchant Guild` (`麥林商會`), `Perpetual Recovery` (`永動恢復`, plain Title Case), `Holy Light` (`聖光`), `Royal Capital` (`王都`), `Radiant Priests` (`光輝祭司`), `*Consecrate Weapon*` (`聖化武器`), `*Blessing*` (`祝福`), `*Mass Blessing*` (`群體祝福`), `Knight Sven` (`斯汶騎士`), `Lucas` (`盧卡斯`), and `Ron`. Converted Sven's two silent internal reactions to direct 1st-person inner monologue `[...]`. Kept Sven's unnamed companions gender-neutral. Added idiom/slang tooltips for `幾近於道 / 技近於道`, `以弱勝強`, `潛力股`, and `翻臉不認人`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 312 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`能量耗盡計程車兵` → `能量耗盡的士兵` *soldiers whose weapons had run dry*, `作戰計程車兵` → `作戰的士兵` *soldiers fighting along the southern front*), TW S2T artifacts/variants (`瞭解` → `了解` *know*, `訊息` 3× → `消息` *news*, `永續性` → `可持續性` *sustainability*), and author/IME typos (`思考者` → `思考著` *thinking*, `算上一個比較好的訊息` → `算得上` *counts as*). Harmonized `迷霧戰士` → `Mist Soldiers`, `Lord Dragan` (`德拉甘閣下`), `Metamorphosed Beasts` (`蛻變獸`), `Lord of Sis` (`西斯領主`), `Priest Lucas` (`盧卡斯祭司`), `Young Master Waynes` (`韋恩斯少爺`), `*Holy Light Blessing*` (`聖光祝福`), `*Consecrate Weapon*` (`聖化武器`), `High-Rank Knight` (`高階騎士`), `Mid-Rank Knight` (`中階騎士`), `Malin Merchant Guild` (`麥林商會`), `Great Eastern Expansion` (`王國東境大開拓`), `Sis Territory` (`西斯領`), `Kingdom of Helius` (`赫琉斯王國`), `Sven` (`斯汶`), and `Ron`. Kept unnamed soldiers and knights gender-neutral. Added idiom/slang tooltips for `通風報信`, `萌新`, `香火情`, and `作死`. Converted Ron's rhetorical self-question to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 313 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`營地這邊計程車兵們` → `的士兵們` *the soldiers in this camp*, `無辜計程車兵` → `的士兵` *innocent soldiers*), TW S2T artifacts/variants (`大機率` → `大概率` *almost certainly*, `療愈` → `療癒` *healing*, `儘快` → `盡快` *as soon as possible*, `反覆` → `反復` *contradicting themselves*), and author/IME homophone typos (`直至韋恩斯的險惡用心` → `直指` *pointing straight at Waynes's sinister motives*, `甘願和他一起重複` → `衝鋒` *glad to charge alongside him*). Repaired author rank slip calling Waynes `韋恩斯統領` / `領地衛隊統領` → harmonized to `Deputy Commander Waynes` / `Deputy Commander of the Territory Guard` (matching his Glossary rank `領地衛隊副統領`). Harmonized `Lord of Sis` (`西斯領主`), `Order of Helius` (`赫琉斯的秩序體系`), `High-Rank Knight` (`高階騎士`), `Mid-Rank Knight` (`中階騎士`), `Territory Guard` (`領地衛隊`), `Malin Merchant Guild` (`麥林商會`), `Knight Sven` (`斯汶騎士`), `Young Master Waynes` (`韋恩斯少爺`), `*Consecrate Weapon*` (`聖化武器`), `*Blessing*` (`祝福`), `Mist Soldiers` (`迷霧士兵`), `Lord of Radiance` (`光輝之主`), `Lucas` (`盧卡斯`), and `Ron`. Kept unnamed soldiers gender-neutral. Added idiom/colloquial tooltips for `身先士卒`, `建功立業`, `斬釘截鐵`, `忙昏了頭`, and `回過味來`. Converted Ron's and Lucas's silent thoughts to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 314 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (`得到更充足休息時間計程車兵` → `的士兵` *soldiers returned... properly rested*, `已經在這裡戰鬥許久計程車兵` → `的士兵` *soldiers who had already fought here so long*), TW S2T artifacts/variants (`較大機率` / `大機率` → `概率` *in all likelihood / almost certainly*, `遍佈` → `遍布`, `滿溢位去` 4× → `滿溢出去` *overflowed*, `迴圈往復` → `循環往復` *cycling back and forth*), and author/IME homophone typos (`只有羅恩和盧卡斯只有` → `知道` *only Ron and Lucas knew*, `擴張方向` → `防線` *push the defensive line outward*, `但要用說殺敵的效率的話` → `要說`, `火大殺傷效率` → `擴大` *maximize killing efficiency*, `西斯的領本地` → `西斯領本地`, `過期現在` → `過去現在` *past and present*, `捕捉痕跡地` → `不著痕跡地` *without drawing attention*, `接著為……機會` → `借著` *under the pretext of*, `感知洞察力初中` → `出眾` *extraordinary perception and insight*). Preserved genuine programmer/control terms `即時` (*in real time*) and `Pattern Program` (`秘紋程式`). Harmonized `Perpetual Recovery` (`永動恢復`, plain Title Case), `Territory Guard` (`領地衛隊`), `Malin Merchant Guild` (`麥林商會`), `High-Rank Knight` (`高階騎士`), `Lord of Sis` (`西斯領主`), `Pollution Patterns` (`汙染秘紋`), `Power of Order` (`秩序之力`), `*Blessing*` (`祝福`), `*Consecrate Weapon*` (`聖化武器`), single quotes `'Ron'` for vessel references, `Dragan`, `Waynes`, `Sven`, `Lucas`, and `Ron`. Kept the Malin Merchant Guild High-Rank Knight stationed in camp and unnamed soldiers gender-neutral. Added idiom/colloquial tooltips for `遊刃有餘`, `多此一舉`, `地地道道`, `一百二十萬分的警惕`, and `這不查不要緊，一查嚇一跳`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 315 repairs: repaired TW S2T artifacts/variants (`懷疑物件` 2× incl. heading → `懷疑對象` *prime suspect*, `即時` → `實時` *in real time*, `藉助` 3× → `借助`, `檢視到` → `查看到`, `資料庫` → `數據庫` *database*, `呼叫素材` → `調用素材` *pull raw material* — IT S2T artifact `调用` → `呼叫`, `反覆` → `反復`, `儘管` → `盡管`, `憑藉` → `憑借`, `資訊` 2× → `信息`, `畫素` → `像素` *pixel count*, `人工智慧` → `人工智能` *AI*) and author/IME homophone typos (`反應` → `反映` *reflect*, `不在對` → `不再對` *no longer*, `接著為祝福充能的機會` → `借著` *using the pretext of recharging the Blessing*, `過去的老招牌` → `老照片` *old photo* echoing the same sentence). Preserved genuine programmer/modern terms (`database`, `AI`, `pixel count`). Stripped `【】` around `*Clairvoyance*` (`透視`, italicized to match Ch. 192 & 265). Harmonized `Attribute Panel`, `Pattern Program`, `Body Patterns`, `Pollution Patterns`, `Power of Order`, `Lord of Radiance`, `Holy Light`, `*Blessing*`, `Domain of Chaos`, `Wastelander Elder`, `Mist Soldiers`, `Malin Merchant Guild`, `Great Eastern Expansion` (`王國東境開拓計劃`), `Sis Territory`, `Lord of Sis`, `Dragan`, `Waynes`, single quotes `'Ron'` for vessel references, and `Ron`. Kept the High-Rank Knight Dragan left behind gender-neutral (`they/their`). Rendered Ron's quoted silent thoughts as direct 1st-person inner monologue `[...]` and the final `“唉——”` as `*Sigh—*`. Added idiom/slang tooltips for `雞肋`, `意興闌珊`, `路人甲`, and `幕後黑手`. Added terms `汙染秘紋應用存檔` (*Pollution Pattern Application Archive*) and `汙染秘紋素材庫` (*Pollution Pattern Material Library*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 316 repairs: repaired TW S2T artifacts/variants (`儘管` 4× → `盡管`, `藉口` → `借口`, `訊息` 2× → `消息` *news*, `憑藉` → `憑借`) and author/IME homophone typos (`無辜到那裡去` → `哪裡`, `感知外籍的情況` → `外界` *outside situation*, `處於對德拉甘閣下此次外出安慰的擔憂` → `出於……安危` *out of concern for Lord Dragan's safety*, `開口將出來` → `講出來` *speak up*, `帶時候` → `到時候` *when the time comes*, `德拉甘好像也到過這個時間節點` → `提到過` *had mentioned*, `文法、預言` → `文法、語言` *grammar and rhetoric/language*). Harmonized `*Blessing*` (`祝福`), `High-Rank Knight` (`高階騎士`), `Malin Merchant Guild` (`麥林商會`), `Royal Capital of Helius` (`赫琉斯王都`), `Radiant Priest` (`光輝祭司`), `Holy Light` (`聖光`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Young Master Waynes` (`韋恩斯少爺`), `Lord Dragan` (`德拉甘閣下`), `Sven` (`斯汶`), `Waynes` (`韋恩斯`), and `Ron`. Added idiom tooltip for `擲地有聲`. Added character `Seti` (`塞提`, sex `Male (he/him)`, confirmed by `他` throughout raw Ch. 316; previously the unnamed High-Rank Knight Dragan left in camp) to Section 1 with blank override. No new locations, factions, spells, or ranks.
- Chapter 317 repairs: repaired TW S2T artifacts/variants (`大機率` 2× → `大概率` *almost certainly*, `聯絡` 2× → `聯繫` *connected / contacting*, `儘可能` → `盡可能` *as thoroughly as possible*, `儘管` → `盡管` *even though*, `幹脆` → `干脆` *simply*, `一箇中階騎士` → `一個中階騎士`, `調變` 2× → `調製` IT/signal S2T artifact for *modulated / manipulated*, `巫師遺蹟` → `巫師遺跡`) and author/IME typos (`西斯領是一個壞人` → `西斯領主是一個壞人` missing `主`, *the Lord of Sis to be a bad man*; `反應在身體上` → `反映在身體上` *betrayed itself in his body*). Harmonized `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Pollution Patterns` (`汙染秘紋`), `Arcane Patterns` (`秘紋`), `Power of Order` (`秩序之力`), `Aberrant Beast` (`畸變獸`), `Wizard Ruins` (`巫師遺跡`), `Mental Unified Force` (`精神合力`), `Malin Merchant Guild` (`麥林商會`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Conrad` (`康拉德`), `Waynes` (`韋恩斯`), `Seti` (`塞提`), and `Ron`. Added idiom/slang tooltips for `不卑不亢`, `誰家好人`, `心亂如麻`, `搞風搞雨`, and `實錘`. Converted Seti's and Ron's quoted silent thoughts into direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 318 repairs: repaired TW S2T artifacts/variants (`憑藉` → `憑借`, `磨鍊` → `磨煉`, `瞭解` → `了解`, `汙染資料` → `數據` *polluting the dataset*, `引數` 2× → `參數` *parameters*, `儘可能` → `盡可能`, `除錯` → `調試` *debugging*, `儘管` → `盡管`) and author/IME typos (`深刻了解到` → `深刻了解` extra `到`, `提前準確` → `提前準備` *advance preparation*, `其需要` → `且需要` *also called for*, `短時間類` → `短時間內` *short-term*, missing verb `控制` in `他無法做到[控制]……本能反應`, `他可以控制的盲區` → `他難以/無法控制的盲區` logic slip, `我在人為製造` → `我再人為製造` *even more*, `反應出` → `反映出` *reflected*, redundant `便` in `甚至便變得更加嚴重了`). Preserved genuine modern/CS terms (`big data`, `parameters`, `debugging`). Harmonized `Path of Knighthood` (`騎士道路`), `High-Rank Knight` (`高階騎士`), `Mental Unified Force` (`精神合力`), `Lord of Sis` (`西斯領主`), `Waynes` (`韋恩斯`), `Sven` (`斯汶`), `Lord Dragan` (`德拉甘閣下`), single quotes `'Ron'` for vessel references, and `Ron`. Added idiom/slang tooltips for `泰山崩於前而色不變`, `老狐狸`, `立竿見影`, `天然呆`, `人微言輕`, and `拉下面子`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 319 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`營地這邊計程車氣` → `營地這邊的士氣` *morale in the camp*), TW S2T artifacts/variants (`聯絡` → `聯繫` *connection*, `儘管` 5× → `盡管`, `矇騙` 2× → `蒙騙`, `瞭解` → `了解`, `除錯` → `調試` *debugging*, `反覆` → `反復`, `鍛鍊` → `鍛煉`), and author/IME typos (`想說了反差發現` → `想說的反差發現`, inverted idiom `早說不如晚說` → `晚說不如早說` *sooner rather than later*, missing `事` in `對方不可能做出這種[事]`, `各各` → `個個` *every single one*). Harmonized `Holy Light` (`聖光`), `Mist Soldiers` (`迷霧士兵`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Lord Dragan` (`德拉甘閣下`), `Waynes` (`韋恩斯`), `Seti` (`塞提`), `Sven` (`斯汶`), true body's perspective (`本體視角`), single quotes `'Ron'` for vessel references, and `Ron`. Added idiom/slang tooltips for `堂皇正道`, `殊途同歸`, and `人肉測謊儀`. Added `軀體操控模式` (`Body-Control Modes`), `完全模式` (`Full Mode`), `休眠模式` (`Sleep Mode`), and `反測謊模式` (`Anti-Polygraph Mode`) in plain Title Case (matching `Full Immersion Mode` and `Standby Mode`) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 320 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`贏得更多計程車氣與人心` → `贏得更多的士氣與人心` *win even more morale and loyalty*), TW S2T artifacts/variants (`儘管` → `盡管`, `訊號` 4× → `信號` *signals*, `溢位` → `溢出` *overflowing*, `儘可能` 2× → `盡可能`, `連結` 2× → `連接` *links*, `資訊` → `信息` *information*, `機率` → `概率` *chance*), author/IME typo (`還有繼續衝殺嗎` → `還要繼續衝殺嗎` *are we charging again?*), and author term drift/slips (`完全操控模式` 3× → harmonized to `Full Mode` / `完全模式`; `迷霧騎士` → harmonized to `Mist Soldiers` / `迷霧士兵`, confirmed slip by Ch. 319 & 321; `地球上` → harmonized to `Blue Star`; `聖力` → harmonized to `Holy Light`, shorthand for `聖光之力` powering *Blessings*). Italicized `*Blessings*` and kept `Full Mode`, `Anti-Polygraph Mode`, and `Blue Star` plain Title Case; used single quotes `'Ron'` for vessel references. Added cultural/idiom/slang tooltips for `旁觀者清`, `夷狄入中國，則中國之，中國入夷狄，則夷狄之` (Han Yu's *Yuan Dao*), `轉世投胎`, `高達模型`, and `狠起來連自己都要利用`. Updated `完全模式` (`Full Mode`) in Section 3 to note the Ch. 320 variant `完全操控模式`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 321 repairs: repaired TW S2T artifacts/variants (`儘管` 3× → `盡管`, `訊息` → `消息` *word/news*, `彙報` → `匯報` *report*, `巫師遺蹟` 3× → `巫師遺跡` *wizard ruins*) and author/IME typos (`混度的霧氣` → `混沌的霧氣` *chaotic mist*, `其他放心上的蛻變獸` → `其他方向上的蛻變獸` *other directions*, `態度體系了他` → `態度提醒了他` *reminded him*, `這樣低階騎士` → `這位/這個低階騎士` *this low-rank knight*, `在此之間` → `在此之前` *previously*, `舉世為一` → `舉世唯一` *one of a kind in the entire world*, `無法承托` → `無法襯托/解釋` *couldn't account for*). Harmonized `Anti-Polygraph Mode` (`反測謊模式`, stripped `【】`), `Mid-Rank Knights` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Metamorphosed Beasts` (`蛻變獸`), `Mist Soldiers` (`迷霧士兵`), `Domain of Chaos` (`混亂之域`), `Mist World` (`迷霧世界`), `Lord of Radiance` (`光輝之主`), `Lord of Sis` (`西斯領主`), `Kingdom of Helius` (`赫琉斯王國`), `Royal Capital` (`王都`), `Holy Light` (`聖光`), `Dragan` (`德拉甘`), `Waynes` (`韋恩斯`), `Sven` (`斯汶`), and `Ron` (`羅恩`). Added idiom tooltips for `一朝一夕`, `高深莫測`, and `舉世唯一`. Converted Dragan's direct rhetorical thought to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 322 repairs: repaired TW S2T artifacts/variants (`儘管` 1× → `盡管`, `資訊` 1× → `信息` *truth/information*, `瞭解` 1× → `了解` *know*, `聯絡` 1× → `聯繫` *connect/link*, `遺蹟` 2× → `遺跡` *Ruins Forest / wizard ruins*) and author/IME typos (duplicated `就` in `我就就是知道` → `我就是知道`, missing `為` in `完全是了` → `完全是為了`, stray ASCII `l` in `說出l這種事` → `說出了`, `回到` → `回答` *answer*, `因來厄運` → `引來厄運` *draws misfortune*, missing `其` in `才將暫時平息` → `才將其暫時平息` *quell it*, transposed `有可能迷霧` → `迷霧有可能` *the mist here might*, stray `）` in `基本斷定）西斯領以南`). Harmonized `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Kingdom of Helius` (`赫琉斯王國`), `Wastelander Prince Rebellion` (`荒民王子之亂`), `Mist World` (`迷霧世界`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Ruins Forest` (`遺蹟森林`), `wizard ruins` (`巫師遺跡`), `Malin Merchant Guild` (`麥林商會`), `Lord Dragan` (`德拉甘閣下`), `Knight Seti` (`塞提騎士`), `Sven` (`斯汶`), `Waynes` (`韋恩斯`), `Ron` (`羅恩`), and `true form's perspective` (`本體視角`). Added idiom tooltip for `靈光一閃`. Converted Dragan's quoted thought to direct 1st-person inner monologue `[...]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 323 repairs: repaired TW S2T artifacts/variants (`被檢測物件` 1× → `被檢測對象` *subject being tested*, `藉口` 1× → `借口` *excuse*, `藉助` 1× → `借助` *through*, `看做` 1× → `看作` *regarded as*, `許可權` 3× → `權限` *permissions*, `連結` 1× → `連接` *bond*) and author/IME typos (`模糊兩可` 1× → `模稜兩可` *ambiguous*, `就在容易不過了` 1× → `就再容易不過了` *couldn't be easier*, stray `?` in `盧卡斯祭司？` 1× → `盧卡斯祭司。`, `你說的有些道路` 1× → `你說得有些道理` *make a fair point*, `出生西斯領` 1× → `出身西斯領` *hails from Sis Territory*, `證明作用` 1× → `正面作用` *positive effect*). Stripped `【】` around `Enemy of the World` (`世界的敵人`, plain Title Case) and `[quenching one's thirst with poison]` (`飲鴆止渴`). Harmonized `High-Rank` (`高階`), `Apostle of the Holy Light` (`聖光使徒`), `Radiant Priest` (`光輝祭司`), `Holy Light` (`聖光`, neuter `it/its`), `Lord of Radiance` (`光輝之主`, capitalized `Him`), `Holy Light permissions` (`聖光權限`), `Path of the Holy Light` (`聖光之道`), `Holy Light's perspective` (`聖光視角`), `Pollution Patterns` (`汙染秘紋`), `Transcendent Patterns` (`超凡秘紋`), `Mist World` (`迷霧世界`), `Interstitial Space` (`間域`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Priest Lucas` (`盧卡斯祭司`), `Knight Ron` (`羅恩騎士`), `Dragan` (`德拉甘`), `Seti` (`塞提`), and `Waynes` (`韋恩斯`). Added idiom tooltips for `一體兩面` and `飲鴆止渴`. Added `聖光符文` (*Holy Light Rune*) and `世界的敵人` (*Enemy of the World*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 324 repairs: repaired TW S2T artifacts/variants (`即時` 1× in heading → `實時` *Real-Time*, `許可權` 13× → `權限` *permissions*, `支援` 1× → `支持` *supporting*, `同化程序` 1× → `同化進程` *assimilation process*, `瞭解` 1× → `了解` *understood*, `藉由` 1× → `借由` *through*, `大機率` 1× → `大概率` *most likely*, `儘管` 1× → `盡管` *even though*) and author/IME/censorship typos (`地球` 1× → harmonized to `Blue Star`, `虧欠` 1× → `虧損` *bleeding red / losing money*, duplicated `並` in `並並不` 1× → `並不`, `扣除` 1× → slip for `發放` / `結算` *credited*, `收穫` 1× → `收回` *reclaimed*, `被的考慮` 1× → `別的考慮` *other considerations*, `即使` 1× → `就是` *would be*, `更有甚至` 1× → `更有甚者` *worse still*, `人體群體` 1× → `人類群體` *human groups*, Qidian-censored `方**` 1× → `方法論` *methodology*, duplicated `是` in `最重要的是還是` 1× → `最重要的還是`, `中午之間` 1× → `中午之前` *before noon*, trailing comma at end of paragraph 1 and stray period splitting the `間域` / `世界之主` conditional sentence). Harmonized `Holy Light` (`聖光`, neuter `it/its`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light permissions` (`聖光權限`), `Path of the Holy Light` (`聖光之道`), `Pollution Patterns` (`汙染秘紋`), `Interstitial Space` (`間域`), `Mist World` (`迷霧世界`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Blue Star` (`藍星`), `Dragan` (`德拉甘`), `Lucas` (`盧卡斯`), `Waynes` (`韋恩斯`), and `Ron` (`羅恩`). Added idiom/slang tooltips for `不見兔子不撒鷹`, `開源`, `隨波逐流`, `不共戴天`, `二五仔`, `防不勝防`, and `推波助瀾`. Converted Ron's quoted inner thought to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 325 repairs: repaired TW S2T artifacts/variants (`療愈` 1× → `療癒` *healing*, `儘管` 2× → `盡管` *even though*, `許可權` 8× → `權限` *permissions*, `連結` 1× → `連接` *bond/link*, `大機率` 1× → `大概率` *most likely*, `唸誦` 2× / `唸完` 1× → `念誦` / `念完` *recited*) and author/IME typos (`不然不會盲目服從領主` 1× → `固然` / `雖然` *although they wouldn't blindly obey*, `刷共享` 1× → `刷貢獻` *rack up contributions*, `對於的神恩` 1× → `對應的神恩` *corresponding Divine Grace*, `半天一頁` 1× → `半天一夜` *half a day and a night*, missing `易` and `被` in `很容就會人鑽空子` 1× → `很容易就會被人鑽空子` *far too easy for people to exploit loopholes*). Stripped `【】` around `Divine Grace` (`神恩`, plain Title Case). Harmonized `*Consecrate Weapon*` (`聖化武器`), `*Holy Light Blessing*` (`聖光祝福`), `Holy Light` (`聖光`, neuter `it/its`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light permissions` (`聖光權限`), `Path of the Holy Light` (`聖光之道`), `Apostle of the Holy Light` (`聖光使徒`), `Radiant Maxim` (`光輝箴言`), `Mist Soldiers` (`迷霧士兵`), `world origin` (`世界本源`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Waynes` (`韋恩斯`), `Theodore` (`西奧多`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Kept unnamed wounded soldiers gender-neutral. Added idiom/slang tooltips for `刷業績工具人`, `授人以漁`, `常年累月`, and `鑽空子`. Added term `神恩` (*Divine Grace*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 326 repairs: repaired TW S2T artifacts/variants (`幹預` 1× → `干預` *interfere*, `隻有` 1× → `只有` *only*, `連結` 3× → `連接` *link up / bond*, `儘管` 1× → `盡管` *even though*, `繫結` 1× → `綁定` *bound to*, `儘可能` 2× → `盡可能` *as little/much as possible*, `訊號` 6× → `信號` *signals*, `腦機介面` 1× → `腦機接口` *brain-computer interfaces*, `資料` 1× → `數據` *dataset*, `併為` 1× → `並為` *and*, `啟用` 1× → `激活` *activating*, `瞭解` 1× → `了解` *understanding*, `大機率` 1× → `大概率` *very likely*) and author/IME typos (`往大了說了` 1× → extra `了`, `深度深度` 1× → duplicated `深度`, `去距離儀式中的諸多細節` 1× → `記錄` *log/record*, `強大的一定程度` 1× → `強大到一定程度` *strong enough*, `地球` 3× → harmonized to `Blue Star`, `建立了大腦思考訊號建立出足夠準確的模型` 1× → duplicated `建立`, `也就說` 1× → `也就是說` *in other words*). Stripped `「」` around `Gaze of the Lord of Radiance` (`光輝之主的注視`) and `Alpha` (`阿爾法`), and `【】` around `mind reading` (`讀心術`). Harmonized `*Consecrate Weapon*` (`聖化武器`), `Divine Grace` (`神恩`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light` (`聖光`), `Apostle of the Holy Light` (`聖光使徒`), `High-Rank Knight` (`高階騎士`), `Mental Unified Force` (`精神合力`), `Radiant Maxim` (`光輝箴言`), `Kingdom of Helius` (`赫琉斯王國`), `Blue Star` (`藍星`), `Waynes` (`韋恩斯`), `Theodore` (`西奧多`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added idiom/slang tooltips for `妥妥地……安插間諜` and `亮劍`. Converted Ron's two quoted inner thoughts to `[MONOLOGUE]`. Added `光輝之主的注視` (*Gaze of the Lord of Radiance*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 327 repairs: repaired TW S2T artifacts/variants (`資訊` 1× → `信息` *information*, `執行機制` 1× → `運行機制` *operating mechanism*, `藉助` 2× → `借助` *used/through*, `連結` 1× → `連接` *bond*, `藉由` 1× → `借由` *through*, `許可權` 1× → `權限` *permission*, `更復雜` 1× → `更複雜` *more complex*, `影片` 1× → `視頻` *video guide*) and author/IME typos (`不是很難理解` 1× → `不是很能理解` / `很難理解` double-negative slip *having a hard time understanding*, missing `理解` in `無法[理解]這個神術背後的設計原理` 1×, `一具拿下` 1× → `一舉拿下` *in one fell swoop*), and clarified the slightly inverted contrast phrasing in raw L65 (`不同於之前的聖化武器神術，更側重於……`). Preserved genuine programmer/corporate metaphors (`打包` *packaged*, `執行程式` *executable program*, `小股東`/`大股東` *minority/majority shareholder*). Harmonized `聖力` (5×) → `Holy Light`, `*Consecrate Weapon*` (`聖化武器`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light Rune` (`聖光符文`), `Holy Light's perspective` (`聖光視角`), `Lucas` (`盧卡斯`), `Dragan` (`德拉甘`), `Waynes` (`韋恩斯`), and `Ron` (`羅恩`). Added idiom/slang tooltips for `一覽無遺`, `躺贏`, `開掛`, and `一舉拿下`. Converted Ron's two quoted inner thoughts (`看來又要我來帶飛了！` and `能隱形就好！`) to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 328 repairs: repaired TW S2T artifacts/variants (`資料庫` 3× incl. title → `數據庫` *database*, `區域性` 1× → `局部` *localized*, `逕自` 1× → `徑自` *straight*, `智慧地` 1× → `智能地` *with remarkable intelligence*, `幹想` 1× → `干想` *racking his brains blindly*, `那隻能` 1× → `那只能` *that could only mean*, `資訊` / `資訊量` 8× → `信息` / `信息量` *information / volume of information*, `資料` 1× → `數據` *data*) and author/IME typos (`就然` 1× → `居然` *really / actually*, missing `以` in `那這一次羅恩就[以]盧卡斯為目標` 1×, grammar slip `徹底的消失` 1× → `徹底地消失`). Preserved genuine programmer/tech metaphors (`打包` *packaged*, `程式` *program*, `數據庫` *database*, `命令` *command*, `數據` *data*). Harmonized `*Blessing*` (`祝福神術`), `*Consecrate Weapon*` (`聖化武器`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light Rune` (`聖光符文`), `Holy Light's perspective` (`聖光視角`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Lord of Sis` (`西斯領主`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added idiom tooltip for `提綱挈領`. Converted Ron's rhetorical self-question to `[MONOLOGUE]`. Added `世界資料庫` (*World Database*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 329 repairs: repaired TW S2T artifacts/variants (`資料庫` 2× → `數據庫` *database*, `許可權` 16× incl. `聖光許可權` → `權限` *permissions*, `連結` 9× → `連接` *bond/bonded*, `資料` 7× → `數據` *data*, `儲存` 3× → `保存` *stored/save*, `呼叫` 1× → `調用` IT S2T artifact *pull up/retrieve*, `資訊` 1× → `信息` *information*, `看做` 1× → `看作` *treated as*, `藉助` 1× → `借助` *through*, `大機率` 1× → `大概率` *almost certainly*) and author/IME typos (`地球` 1× → harmonized to `Blue Star`, missing `為` in `將其轉化[為]更宏觀` 1×, `認為創造` 1× → `人為創造` *artificially created*, stray `但` in `但當下次` 1×, awkward collocation `簡化……反饋效率` 1× → *boost the efficiency of future feedback*). Preserved genuine programmer/tech metaphors (`program`, `database`, `command`, `data`). Harmonized `Holy Light permissions` (`聖光權限`), `Apostle of the Holy Light` (`聖光使徒`), `Path of the Holy Light` (`聖光之道`), `Wrath of the World` (`世界之怒`), `Holy Light` (`聖光`, neuter `it/its`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Blue Star` (`藍星`), single quotes `'Ron'` for vessel reference, `Lucas` (`盧卡斯`), `Theodore` (`西奧多`), and `Ron` (`羅恩`). Added cultural/idiom/slang tooltips for `進入體制內`, `碾成齏粉`, `薅了……的羊毛`, and `養肥了再宰`. Converted Ron's quoted inner thought to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 330 repairs: repaired TW S2T artifacts/variants (`儘管` 2× → `盡管` *even if/though*, `許可權` 2× → `權限` *permissions*, `連結` 1× → `連接` *bond*, `資料` 1× → `數據` *data*, `大機率` 1× → `大概率` *almost certainly*, `資料庫` 1× → `數據庫` *database*, `檢視` 1× → `查看` *pull up/inspect*, `儘可能` 1× → `盡可能` *as closely as possible*, `執行邏輯` 1× → `運行邏輯` *operating logic*, `物件` 1× → `對象` *recipient/target*, `想像` 1× → `想象` *imagining*, `繫結` 2× → `綁定` *tie himself to / bound*, `大多陣列織` 1× → `大多數組織` classic `數組`→`陣列` CS S2T bug) and Simplified leftover/author/IME typos (`几` 1× → `幾`, duplicated `如果` in `如果光輝之主如果真是` 1×, `有多了一些` 1× → `又多了一些` *yet another thread of connection*). Stripped `【】` around `神` (*a god*) and `古拉塔斯劍術研究會` (`Gustala Swordsmanship Research Society`). Converted pure SFX `“嘣——”` to `*boom!*`. Harmonized `古拉塔斯` (3×) → *Gustala*, `*Dragon-Roar Secret Sword* Inheritance` (`龍嘯秘劍傳承`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light permissions` (`聖光權限`), `Apostle of the Holy Light` (`聖光使徒`), `Path of the Holy Light` (`聖光之道`), `True God` (`正神`), `Pollution Patterns` (`汙染秘紋`), `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Kingdom of Helius` (`赫琉斯王國`), `Malin Merchant Guild` (`麥林商會`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added cultural/idiom/slang tooltips for `心血來潮`, `暴雷`, `擺爛、躺平`, `噶了`, and `抱緊……大腿`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 331 repairs: repaired TW S2T artifacts/variants (`資料庫` 7× → `數據庫` *database*, `許可權` 3× incl. `聖光許可權` → `權限` *permissions*, `資料` 2× → 1× genuine *dossier/file* and 1× `數據` *data*, `資訊` 1× → `信息` *information*, `瞭解` 1× → `了解` *understanding*, `搜尋` 1× → `搜索` *searches*, `支援` 1× → `支持` *backing/support*, `大機率` 1× → `大概率` *almost certainly*, `想像` 1× → `想象` *imagining*, `侷限` 1× → `局限` *confined to*, `幹預` 1× → `干預` *interfere with* classic `干`→`幹` homograph bug) and author/IME typos (`地球上` 2× → harmonized to `Blue Star`, missing `可以` in `不過，倒也發散一下思維` 1×, duplicated `因為因為` 1×, missing `以` in `甚至是[以]各國官方組織的形式進行` 1×, `權力` 1× → `權利` *right to refuse research*). Preserved genuine programmer/tech metaphors (`database`, `query command`, `Query`, `Modify`, `Delete`, `Insert`, `virus`). Stripped `【】` around `改變現實` (*Altering Reality*, plain Title Case), `世界` (*the World*), `查詢` / `修改` / `刪除` / `插入` (plain Title Case), and `學者詛咒` / `求知詛咒` (*Scholar's Curse* / *Curse of Seeking Knowledge*). Harmonized `Lord of Radiance` (`光輝之主`), `Church of the Lord of Radiance` (`光輝之主教會`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light permissions` (`聖光權限`), `Path of the Holy Light` (`聖光之道`), `World Database` (`世界資料庫`), `Kingdom of Helius` (`赫琉斯王國`), `Six Nations of the Continent` (`大陸六國`), `Blue Star` (`藍星`), `Conrad` (`康拉德`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added cultural/idiom/pop-culture tooltips for `體制內`, `逆天`, and `智子`. Converted Ron's two quoted inner thoughts (`還是缺人啊！` and `聖光之力真的能夠淨化這種詛咒嗎？或許吧！`) to `[MONOLOGUE]`. Added `改變現實` (*Altering Reality*) and `學者詛咒 / 求知詛咒` (*Scholar's Curse / Curse of Seeking Knowledge*) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 332 repairs: repaired TW S2T artifacts/variants (`儘管` 3× → `盡管` *even though*, `想像` 1× → `想象` *believe/imagine*, `藉助` 2× → `借助` *through/using*, `瞭解` 1× → `了解` *gleaned/understood*, `儘快` 1× → `盡快` *as soon as possible*, `許可權` 2× incl. `聖光許可權` → `權限` *permissions*, `視窗期` 1× → `窗口期` IT S2T artifact *window of opportunity*, `當做` 1× → `當作` *act as though*) and author/IME typos (`地球上` 2× → harmonized to `Blue Star`, `權力` 1× → `權利` *right to refuse research*, `目光` 1× → `目前` *at present*, `持續不斷的滲透` 1× → `持續不斷地滲透`, period break before continuation `一旦完成。` 1×). Stripped `【】` around `真·改變天地`, `迷霧世界` (*Mist World*), `超凡神力·改變現實` (*Transcendent Divine Power: Altering Reality*), `改變現實` (*Altering Reality*), and `反測謊模式` (*Anti-Polygraph Mode*). Harmonized `Kingdom of Helius` (`赫琉斯王國`), `Knight Order (the Senate)` (`騎士團（議會）`), `Great Knights` (`大騎士`), `Aberrant Beasts` (`畸變獸`), `Evil Spirits` (`邪靈`), `Wastelanders` (`荒野之民`), `Transcendent creatures` (`超凡生物`), `Path of Knighthood` (`騎士道路`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light's perspective` (`聖光視角`), `Holy Light permissions` (`聖光權限`), `Interstitial Space` (`間域`), `Mist World` (`迷霧世界`), `Malin Merchant Guild` (`麥林商會`), `Scholar's Curse` (`學者詛咒`), `Lord of Radiance` (`光輝之主`), `Anti-Polygraph Mode` (`反測謊模式`), `Blue Star` (`藍星`), `Conrad` (`康拉德`), `Waynes` (`韋恩斯`), `Dragan` (`德拉甘`), and `Ron` (`羅恩`). Added cultural/idiom/slang tooltips for `大義名分`, `外掛`, `純白板穿越者`, `修身齊家治國平天下`, and `窮則獨善其身、達則兼濟天下`. Converted Ron's quoted inner thought (`必須儘快獲得更多聖光許可權！`) to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 333 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bugs (2×: `經過輪番休整計程車兵們` → `的士兵們`, `附近正在戰鬥計程車兵` → `的士兵`), TW S2T artifacts/variants (`許可權` 9× incl. `聖光許可權` → `權限` *permissions*, `資訊` 4× → `信息` *information*, `資料庫` 2× → `數據庫` *database*, `模版` 2× → `模板` *template*, `儘管` 2× → `盡管` *even though*, `被檢測物件` 1× → `被檢測對象` *subject being tested*, `連結` 1× → `連接` *linking*, `大機率` 1× → `大概率` *almost certainly*, `變數` 1× → `變量` *complications/variables*), and author/IME typos (`只能有檢測者看到` 1× → `只能由檢測者看到` *only by the caster*, `選做` 1× → `選作` *pick as*, `檢查神術` 1× → `檢測神術` *detection divine art*, missing `下` in `在羅恩還算鎮定的目光[下]` 1×, `提示` 1× → `提升` *boost/increase*, `這麼快的提升` 1× → `這麼快地提升`, stray comma in `正思索著，神術反饋的那些資訊` 1×, `接見施法` 1× → `間接施法` *casting indirectly*). Stripped `【】` around `陣營檢測` (`*Alignment Detection*` in body text, plain in H1/INDEX), `聖光原理直覺` (`Holy Light Principle Intuition`), and `聖光許可權` (`Holy Light permissions`). Harmonized `古拉塔斯` (1×) → *Gustala*, `Mist Soldiers` (`迷霧士兵`), `Lord of Radiance` (`光輝之主`, capitalized `He`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light Runes` (`聖光符文`), `World Database` (`世界資料庫`), `Enemy of the World` (`世界之敵`), `Order` (`秩序`), `Waynes` (`韋恩斯`), `Lucas` (`盧卡斯`), `Sven` (`斯汶`), and `Ron` (`羅恩`). Added cultural/idiom tooltips for `可遇而不可求` and `四腳朝天`. Converted Ron's silent inner thoughts (`總不至於全憑祭司一張嘴吧？` and `可惜啊！`) to `[MONOLOGUE]`. Added divine art `陣營檢測` (*Alignment Detection*) and term `聖光原理直覺` (Holy Light Principle Intuition) to Section 3. No new named characters, locations, factions, ranks, or sex reveals.
- Chapter 334 repairs: repaired TW S2T artifacts/variants (`聯絡` 1× → `聯繫` *connection/link*, `儘快` 1× → `盡快` *as soon as possible*, `連結` 2× → `連接` *bond/connection*, `迴歸` 3× → `回歸` *return*, `迴圈` 1× → `循環` *cycle*, `一箇` 1× → `一個`) and author/IME typos (`可之前的世界` 1× → `和` *with the previous world*, stray filler `嗯！` in `還有一點時間嗯！` 1×, `不加掩飾地說法` 1× → `的說法`, character name slip `盧卡斯使用邪術` 1× → `韋恩斯使用邪術` *Waynes was using evil sorcery*, `之間那些金光` 1× → `只見` *saw those specks of golden light*). Stripped `【】` around `祝福神術` (`*Blessing*`) and `世界之怒` (`Wrath of the World`, plain Title Case). Harmonized `耀光打擊` → `*Blazing Light Strike*` (avoiding generic `Radiance` to prevent collision with `Lord of Radiance` = `光輝之主`), `*Consecrate Weapon*` (`聖化武器`), `Lord of Radiance` (`光輝之主`, capitalized `He/Him/His`), `Holy Light` (`聖光`, neuter `it/its`), `Apostle of the Holy Light` (`聖光使徒`), `Radiant Priest` (`光輝祭司`), `Enemy of the World` (`世界之敵`, plain Title Case), `Mist Soldiers` (`迷霧戰士` / `迷霧士兵`), `Pollution` (`汙染`), `High-Rank Knight` (`高階騎士`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Theodore` (`西奧多`), `Dragan` (`德拉甘`), `Waynes` (`韋恩斯`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added cultural/idiom/slang tooltips for `亂世用重典，沉痾下猛藥`, `重拾舊山河`, and `刷業績`. Converted Ron's and Lucas's silent inner thoughts to `[MONOLOGUE]`. Added divine art `耀光打擊` (`*Blazing Light Strike*`) to Section 3. No new named characters, locations, factions, ranks, or sex reveals.
- Chapter 335 repairs: repaired TW S2T artifacts/variants (`想像` 1× → `想象` *imagine*, `藉由` 1× → `借由` *through*, `連結` 1× → `連接` *bond*, `儘管` 1× → `盡管` *even though*, `例項` 2× → `實例` *concrete examples*, `許可權` 1× → `權限` *permissions*, `迴圈` 5× → `循環` *loop*) and author/IME typos (`移居` 1× → `一舉` *in a single stroke*, `行程` 1× → `形成` *formed*, `光耀打擊` 1× → `耀光打擊` *Blazing Light Strike* Ch. 334 name slip, `目光` 1× → `目前` *at present* echoing Ch. 332, `發出信仰` 1× → `發出信號` *sent the signal*). Stripped `【】` around `太陽之力` (5× → `Power of the Sun`, plain Title Case) and `寒冰護體` (1× → `*Frost Body Protection*`). Harmonized `聖力` (2×) → `Holy Light`, `*Consecrate Weapon*` (`聖化武器`), `Lord of Radiance` (`光輝之主`, capitalized `He`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light's perspective` (`聖光視角`), `Holy Light Runes` (`聖光符文`), `Holy Light permissions` (`聖光權限`), `Bloodline Technique` (`血脈秘法`), `Mist Soldiers` (`迷霧士兵`), `Dragan` (`德拉甘`), `Sven` (`斯汶`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Added cultural/idiom tooltips for `鏡花水月` and `開疆拓土`. Converted Ron's quoted silent inner thought (`這要如何模仿呢？`) to `[MONOLOGUE]`. Added term `太陽之力` (`Power of the Sun`) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 336 repairs: repaired TW S2T artifacts/variants (`療愈` 1× in heading → `療癒` *Healing*, `迴圈` 10× → `循環` *loop*, `儘管` 3× → `盡管` *even though*, `相容性` 1× → `兼容性` *compatibility*, `驚撥出聲` 1× → `驚呼出聲` classic TW S2T `呼出`→`撥出` boundary bug *blurted out in astonishment*) and author/IME typos (`這也的變化` 1× → `這樣的變化` *that feedback*, extra `為` in `並未為給它取` 1×, `實在大小` / `實在體積` 2× → `實際大小` / `實際體積` *actual size/volume*, `光耀打擊` 1× → `耀光打擊` *Blazing Light Strike* recurring Ch. 334 name slip). Stripped `【】` around `聖焰加持` (`*Sacred Flame Blessing*` in body text, plain in H1/INDEX), `聖化武器神術` / `聖化武器` (`*Consecrate Weapon*`), and `聖化武器·聖焰加持` (`*Consecrate Weapon: Sacred Flame Blessing*`). Harmonized `聖力` (10×) → `Holy Light`, `Holy Light's perspective` (`聖光視角`), `Holy Light Runes` (`聖光符文`), `Life Energy` (`生命能量`), `Kingdom Gold Coin` (`王國金幣`), `Mist Soldiers` (`迷霧士兵`), `Knight Sven` (`斯汶騎士`), `Lucas` (`盧卡斯`), and `Ron` (`羅恩`). Converted Sven's silent rationalization to `[MONOLOGUE]`. Added divine art `聖焰加持` (`*Sacred Flame Blessing*`) to Section 3. No new named characters, locations, factions, ranks, or sex reveals.
- Chapter 337 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`正在戰鬥計程車兵` 1× → `的士兵`), TW S2T artifacts/variants (`藉助` 3× → `借助` *through/using*, `迴圈` 1× → `循環` *loop*, `支援` 1× → `支持` *backing/support*, `儘管` 3× → `盡管` *even though*, `不瞭解` 1× → `不了解` *didn't grasp*, `大機率` 1× → `大概率` *very likely*, `憑藉` 1× → `憑借` *with/relying on*), and author/IME typos (`能為致命的缺陷` 1× → `成為` *become a fatal flaw*, `最大限度的掌控身體` 1× → `最大限度地`, `大多是騎士` 1× → `大多數` *most knights*, name slip `斯文` 1× → `斯汶` *Sven*, `回復` 1× → `恢復` *restore*, `在加持幾枚金幣` 1× → `再加持` *bless a few more coins*, divine art name slip `聖焰強化` 1× → `聖焰加持` `*Sacred Flame Blessing*` matching Ch. 336). Stripped `【】` around `聖焰強化` (`*Sacred Flame Blessing*`). Harmonized `聖力` (1×) → `Holy Light`, `*Consecrate Weapon*` (`聖化武器`), `Life Energy` (`生命能量`), `Kingdom Gold Coin` (`王國金幣`), `Mist Soldiers` (`迷霧士兵`), `Malin Merchant Guild` (`麥林商會`), `Royal Capital` (`王都`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Great Knight` (`大騎士`), `Knight Sven` (`斯汶騎士`), `Priest Lucas` (`盧卡斯祭司`), and `Knight Ron` (`羅恩騎士`). Added cultural/idiom tooltips for `陰差陽錯`, `耳濡目染`, `玩命`, and `如獲至寶`. Converted Sven's silent rhetorical question (`可這修復暗傷真的那麼簡單嗎？`) to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 338 repairs: repaired TW S2T artifacts/variants (`藉口` 1× → `借口` *on the pretext of*, `反覆` 1× → `反復` *over and over*, `許可權` 6× incl. `聖光許可權` → `權限` *permissions*, `大機率` 1× → `大概率` *almost certainly*, `儘量` 1× → `盡量` *as much as possible*, `一箇` 1× → `一個`) and author/IME typos (recurring Ch. 337 divine art name slip `聖焰強化` 2× → `聖焰加持` `*Sacred Flame Blessing*`, `選好了目光` 1× → `選好了目標` *locking onto a target*, `也會發現和斯汶那樣的場景` 1× → `也會發生` *the exact same scene played out*, missing `不` in `根本需要反覆擊殺` 1× → `根本不需要`, `天塌下來又高個頂著` 1× → `有高個頂著` *if the sky falls*, `沒有對手輔助` 1× → `沒有隊友輔助` *without teammates covering*, missing `的` in `數量就是最好戰陣` 1× → `最好的戰陣`). Stripped `【】` around `聖焰強化` (`*Sacred Flame Blessing*`). Harmonized `*Consecrate Weapon*` (`聖化武器`), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light permissions` (`聖光權限`), `Path of the Holy Light` (`聖光之道`), `world origin` (`世界本源`), `Formal Knights` (`正式騎士`), `Mid-Rank Knight` (`中階騎士`), `Transcendent Weapon` (`超凡武器`), `Battle Formation` (`戰陣`), `Mist Soldiers` (`迷霧士兵`), `Sis Territory` (`西斯領`), `Sven` (`斯汶`), and `Ron` (`羅恩`). Kept the six Formal Knights and Mist Soldiers gender-neutral. Added cultural/idiom tooltips for `躍躍欲試`, `天塌下來有高個頂著`, and `奮不顧身`. Converted Ron's and Sven's silent thoughts (`難道是殺敵效率太高影響了世界解析迷霧之力？`, `應該是這樣沒錯了！`, and `果然！我的感覺沒錯！`) to `[MONOLOGUE]`. Added term `聖焰火炬` (`Sacred Flame Torch`, plain Title Case) to Section 3. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 339 repairs: repaired TW S2T artifacts/variants (`想像` 1× → `想象` *imagine*, `區域性` 1× → `局部` *local sector*, `訊號` 3× → `信號` *signal*, `瞭解` 1× → `了解` *find out*, `儘管` 1× → `盡管` *even though*, `迴歸` 1× → `回歸` *back where they started*) and author/IME typos (duplicated `開始` in `開始從他的手臂開始` 1×, `不再話下` 1× → `不在話下` *nothing to worry about*, `主意` 1× → `注意` *attention*, recurring Ch. 337–338 divine art name slip `聖焰強化神術` 1× → `聖焰加持` `*Sacred Flame Blessing*`, missing `上` in `事實[上]` 1×, `憑白` 1× → `平白` *pointlessly*). Stripped `【】` around `體力` (`'stamina'`). Harmonized `聖力` (1×) → `Holy Light`, `sacred flame` (lowercase in prose, matching Ch. 336–338), `*Sacred Flame Blessing*` (`聖焰加持`), `*Consecrate Weapon*` (`聖化武器`), `Radiant Priest` (`光輝祭司`), `Formal Knights` (`正式騎士`), `Battle Formation` (`戰陣`), `Mist Soldiers` (`迷霧士兵`), `Sis Territory` (`西斯領`), `Royal Capital` (`王都`), `people of Order` (`秩序之民`), `extradimensional power` (`域外之力`), `Lucas` (`盧卡斯`), `Sven` (`斯汶`), and `Ron` (`羅恩`). Kept the older warrior and unnamed soldiers gender-neutral. Added cultural/idiom/colloquial tooltips for `以戰養戰`, `放開了手腳`, `兜底`, `臉上的表情十分精彩`, and `包打一切`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 340 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`戰場上計程車兵們` 1× → `的士兵們`), TW S2T artifacts/variants (`牴觸` 1× → `抵觸` *resistance*, `儘管` 2× → `盡管` *even though*, `掌握瞭` 1× → `掌握了` *wielding*, `分佈` 1× → `分布` *spaced/distributed*, `巫師遺蹟` 4× → `巫師遺跡` *wizard ruins*, `檢視` 1× → `查看` *go check*), and author/IME typos (`機會變成` 1× → `就會變成` *might very well become*, `驚人是神術` 1× → `驚人的神術` *a divine art this astonishing*, `不知道都說什麼好` 1× → `不知道該說什麼好` *at a loss for words*, recurring Ch. 337–339 divine art name slip `聖焰強化神術` 2× → `聖焰加持` `*Sacred Flame Blessing*`). Harmonized `sacred flame` (lowercase in prose, matching Ch. 336–339), `*Sacred Flame Blessing*` (`聖焰加持`), `Holy Light` (`聖光`), `Order` (`秩序`), `people of Order` (`秩序之民`), `extradimensional power` (`域外之力`), `Formal Knight` (`正式騎士`), `High-Rank Knight` (`高階騎士`), `Mist Soldiers` (`迷霧士兵`), `Aberrant Beast` (`畸變獸`), `Malin Merchant Guild` (`麥林商會`), `Kingdom of Helius` (`赫琉斯王國`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Dragan` (`德拉甘`), `Seti` (`塞提`), `Waynes` (`韋恩斯`), `Lucas` (`盧卡斯`), `Sven` (`斯汶`), and `Ron` (`羅恩`). Kept the Territory Guard subordinate gender-neutral. Added cultural/idiom/colloquial tooltips for `撥亂反正`, `大殺四方`, `拿捏`, `大局當前`, `叫號`, and `不是一天兩天的事`. Converted Ron's silent epiphany (`聖焰務必要加大研究力度！`) to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 341 repairs: repaired TW S2T artifacts/variants (`儘管` 3× → `盡管`, `訊號` 1× → `信號` *signal*, `訊息` 1× → `消息` *word*, `反覆` 1× → `反復` *repeatedly*, `大機率` 1× → `大概率` *almost certainly*, `巫師遺蹟` 1× → `巫師遺跡` *wizard ruins*) and author/IME typos (`都都被` 1× → duplicated `都`, `看了韋恩斯一樣` 1× → `一眼` *gave Waynes a meaningful look*, missing `官` in `那些指揮[官]` 1× *those commanders*). Harmonized `sacred flame` (lowercase in general prose), `Transcendent Weapon` (`超凡武器`), `Battle Formation` (`戰陣`), `Mist Soldiers` (`迷霧士兵`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Seti` (`塞提`), `Waynes` (`韋恩斯`), `Sven` (`斯汶`), `Dragan` (`德拉甘`), and `Ron` (`羅恩`). Added cultural/idiom/slang tooltips for `灰飛煙滅`, `明牌`, `高層有鬼`, and `話裡話外`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 342 repairs: repaired TW S2T artifacts/variants (`一箇` 1× → `一個`, `訊息` 3× → `消息` *news/word/message*, `儘快` 1× → `盡快` *as fast as possible*, `訊號` 3× → `信號` *signal*, `儘管` 1× → `盡管` *even with*, `資訊` 2× → `信息` *message/information*), author/IME typos (`蔓延到手臂上的盛宴` 1× → `聖焰` *sacred flame*, `不在排斥出手` 1× → `不再` *no longer shied away*, `父親的吃到` 1× → `遲到` *running late*, missing `不` in `連高階騎士的門檻都[不]能摸到` 1×, author faction-name slip `明水商會` 1× → `麥林商會` *Malin Merchant Guild*, missing `時間內` in `極短的[時間內]成就高階` 1×, missing subject `德拉甘` in `在收到塞提訊號後，他眉頭微皺` 1×), and 9× malformed opening Chinese quotes `“` used as closing quotes plus 3× ASCII `...` ellipses in the final section. Harmonized `奧拓` (1×) → *Otto*, `sacred flame` (lowercase in general prose), `Holy Light's perspective` (`聖光視角`), `Mid-Rank Knight` (`中階騎士`), `High-Rank Knight` (`高階騎士`), `Mist Soldiers` (`迷霧士兵`), `Malin Merchant Guild` (`麥林商會`), `Sis Territory` (`西斯領`), `Lord of Sis` (`西斯領主`), `Seti` (`塞提`), `Waynes` (`韋恩斯`), `Dragan` (`德拉甘`), and `Ron` (`羅恩`). Added cultural/idiom tooltips for `灰飛煙滅`, `搶食`, and `半隻腳踏進……門檻`. Converted Waynes's and Seti's silent thoughts to `[MONOLOGUE]`. No new named characters, locations, factions, spells, ranks, or sex reveals.
- Chapter 343 repairs: repaired classic `69shuba.tw` `計程車` splitting `的士` bug (`營地裡計程車兵們` 1× → `的士兵們`), TW S2T artifacts/variants (`資訊流` / `關鍵資訊` 2× → `信息`, `千萬只` 1× → `千萬隻`), 38× malformed opening Chinese quotes `“` used as closing quotes, and 35× ASCII `...` ellipses. Preserved genuine programmer metaphor `古老的程式` (*ancient program*). Harmonized `sacred flame` (lowercase in general prose), `Holy Light` (`聖光`, neuter `it/its`), `Holy Light's perspective` (`聖光視角`), `High-Rank Knight` (`高階騎士`), `Mist Soldier` (`迷霧士兵`), `Lord of Sis` (`西斯領主`), `Waynes` (`韋恩斯`), `Dragan` (`德拉甘`), `Seti` (`塞提`), `Lucas` (`盧卡斯`), `Monte` (`蒙特`), and `Ron` (`羅恩`). Added cultural/idiom tooltips for `心領神會`, `千鈞一髮`, and `救命稻草`. Converted Ron's silent inner thoughts (`果然...`, `完美容器？這是什麼意思？`, `降臨？西斯領主怎麼會知道他是穿越者？`, and `始祖血脈？`) to `[MONOLOGUE]`. Formatted corrosive SFX (`*sizzle*`) in italics. Added terms `混沌領主` (*Chaos Lord*) and `始祖血脈` (*Primordial Bloodline*) to Section 3. Note: Waynes dies in Ch. 343 (sacrificed by the Lord of Sis). No new named characters, locations, factions, or sex reveals.
- `999_Author_Note.md` repairs: repaired TW S2T variant (`儘量` 1× → `盡量` *do my best*). Added cultural slang tooltip for `可能會鴿`. No story content.
- `999_Author_Note_2.md` repairs: repaired TW S2T variant (`儘快` 1× → `盡快` *as soon as I can*). Checked `盡量` (1×, already standard), `資料` (1×, genuine *reference materials*), and `有可能` (1×, clean). Italicized book titles (*Arcane*, *Transcendent Rise in the Post-Wizard Era*, *Chateau's Journey in Netheril*; romanized `夏多` as Chateau). Added cultural tooltips for `起點`, `閱盡紅塵`, `群裡`, `十五`, and `存稿`. No story content.