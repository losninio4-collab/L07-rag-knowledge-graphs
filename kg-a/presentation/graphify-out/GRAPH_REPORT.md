# Graph Report - kg-a  (2026-12-08)

## Corpus Check
- Corpus is ~6,558 words - fits in a single context window. You may not need a graph.

## Summary
- 314 nodes · 318 edges · 10 communities (9 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Africa: Nigeria, Democratic Republic of the Congo +56
- Asia: India, China +52
- Europe: Russia, Germany +52
- North America: United States, Mexico +39
- No continent listed: Adélie Land, Antarctica +25
- Oceania: Australia, Papua New Guinea +23
- Build script
- South America: Brazil, Colombia +13
- No continent listed: Hong Kong, Macau +6
- Antarctica: British Antarctic Territory

## God Nodes (most connected - your core abstractions)
1. `Continent: Europe` - 59 edges
2. `Continent: Africa` - 58 edges
3. `Continent: Asia` - 54 edges
4. `Continent: North America` - 41 edges
5. `Sheet: Area` - 29 edges
6. `Continent: Oceania` - 25 edges
7. `Continent: South America` - 15 edges
8. `Sheet: Population` - 8 edges
9. `get_tables()` - 4 edges
10. `Workbook countries.xlsx` - 4 edges

## Surprising Connections (you probably didn't know these)
- `Abkhazia: population 244,236 (1 Jan 2022); area 8,665 km2; Asia/Europe; capital Sukhumi` --located_in--> `Continent: Europe`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 1_

## Import Cycles
- None detected.

## Communities (10 total, 1 thin omitted)

### Community 0 - "Africa: Nigeria, Democratic Republic of the Congo +56"
Cohesion: 0.03
Nodes (59): Continent: Africa, Algeria: population 47,400,000 (1 Jan 2025); area 2,381,741 km2; Africa; capital Algiers, Angola: population 38,778,554 (1 Jan 2026); area 1,246,700 km2; Africa; capital Luanda, Benin: population 13,551,992 (1 Jul 2026); area 114,763 km2; Africa; capital Cotonou; Porto-Novo, Botswana: population 2,515,633 (1 Jul 2026); area 582,000 km2; Africa; capital Gaborone, Burkina Faso: population 24,736,828 (1 Jul 2026); area 274,200 km2; Africa; capital Ouagadougou, Burundi: population 12,332,788 (16 Aug 2024); area 27,834 km2; Africa; capital Gitega; Bujumbura, Cameroon: population 29,442,327 (1 Jul 2025); area 475,650 km2; Africa; capital Yaoundé (+51 more)

### Community 1 - "Asia: India, China +52"
Cohesion: 0.04
Nodes (55): Continent: Asia, Abkhazia: population 244,236 (1 Jan 2022); area 8,665 km2; Asia/Europe; capital Sukhumi, Afghanistan: population 43,844,000 (1 Jul 2025); area 652,864 km2; Asia; capital Kabul, Akrotiri and Dhekelia: area 254 km2; Asia; capital Episkopi Cantonment, Armenia: population 3,103,900 (1 Jan 2026); area 29,743 km2; Asia/Europe; capital Yerevan, Azerbaijan: population 10,273,450 (1 Jul 2026); area 86,600 km2; Asia/Europe; capital Baku, Bahrain: population 1,603,260 (30 Jun 2025); area 778 km2; Asia; capital Manama, Bangladesh: population 169,828,911 (14 Jun 2022); area 148,460 km2; Asia; capital Dhaka (+47 more)

### Community 2 - "Europe: Russia, Germany +52"
Cohesion: 0.04
Nodes (55): Continent: Europe, Albania: population 2,335,930 (1 Jan 2026); area 28,748 km2; Europe; capital Tirana, Andorra: population 90,271 (31 Oct 2026); area 468 km2; Europe; capital Andorra la Vella, Austria: population 9,228,795 (1 Oct 2026); area 83,878 km2; Europe; capital Vienna, Belarus: population 9,056,080 (1 Jan 2026); area 207,600 km2; Europe; capital Minsk, Belgium: population 11,956,868 (1 Oct 2026); area 30,528 km2; Europe; capital Brussels, Bosnia and Herzegovina: population 3,402,000 (1 Jul 2025); area 51,209 km2; Europe; capital Sarajevo, Bulgaria: population 6,423,207 (31 Dec 2025); area 110,879 km2; Europe; capital Sofia (+47 more)

### Community 3 - "North America: United States, Mexico +39"
Cohesion: 0.05
Nodes (42): Continent: North America, Anguilla: population 16,010 (31 Dec 2024); area 91 km2; North America; capital The Valley, Antigua and Barbuda: population 106,365 (1 Jan 2026); area 442 km2; North America; capital St. John's, Bahamas: population 398,165 (4 Apr 2022); area 13,880 km2; North America; capital Nassau, Barbados: population 261,692 (31 Dec 2025); area 431 km2; North America; capital Bridgetown, Belize: population 418,982 (1 Jul 2026); area 22,965 km2; North America; capital Belmopan, Bermuda: population 64,055 (1 Jul 2021); area 54 km2; North America; capital Hamilton, Bonaire: area 288 km2; North America; capital Kralendijk (+34 more)

### Community 4 - "No continent listed: Adélie Land, Antarctica +25"
Cohesion: 0.07
Nodes (29): Adélie Land: area 351,000 km2, Antarctica: area 14,200,000 km2, Argentine Antarctica: area 1,461,597 km2, Ashmore and Cartier Islands: area 5 km2, Australian Antarctic Territory: area 5,896,500 km2, Bouvet Island: area 49 km2, Chilean Antarctic Territory: area 1,250,268 km2, Clipperton Island: area 6 km2 (+21 more)

### Community 5 - "Oceania: Australia, Papua New Guinea +23"
Cohesion: 0.08
Nodes (26): Continent: Oceania, American Samoa: population 49,710 (1 Apr 2020); area 199 km2; Oceania; capital Pago Pago, Australia: population 27,921,150 (31 Mar 2026); area 7,741,220 km2; Oceania; capital Canberra, Cook Islands: population 15,040 (1 Jul 2021); area 236 km2; Oceania; capital Avarua, Fiji: population 902,623 (1 Jan 2026); area 18,272 km2; Oceania; capital Suva, French Polynesia: population 279,500 (31 Dec 2025); area 4,167 km2; Oceania; capital Papeete, Guam: population 153,836 (1 Apr 2020); area 541 km2; Oceania; capital Hagåtña, Kiribati: population 120,740 (1 Jul 2021); area 811 km2; Oceania; capital South Tarawa (+18 more)

### Community 6 - "Build script"
Cohesion: 0.19
Nodes (5): clean_name(), flat(), get_tables(), pick(), to_num()

### Community 7 - "South America: Brazil, Colombia +13"
Cohesion: 0.12
Nodes (16): Continent: South America, Argentina: population 46,466,688 (1 Jul 2026); area 2,780,400 km2; South America; capital Buenos Aires, Aruba: population 110,625 (31 Dec 2025); area 180 km2; South America; capital Oranjestad, Bolivia: population 11,365,333 (23 Mar 2024); area 1,098,581 km2; South America; capital La Paz; Sucre, Brazil: population 214,211,951 (1 Jul 2026); area 8,510,346 km2; South America; capital Brasília, Chile: population 20,150,948 (30 Jun 2026); area 756,102 km2; South America; capital Santiago, Colombia: population 53,399,171 (1 Jan 2026); area 1,138,910 km2; South America; capital Bogotá, Ecuador: population 18,243,816 (1 Jul 2026); area 283,561 km2; South America; capital Quito (+8 more)

### Community 8 - "No continent listed: Hong Kong, Macau +6"
Cohesion: 0.14
Nodes (14): Ascension Island: capital Georgetown, Christmas Island: population 1,692 (1 Jan 2021); area 135 km2; capital Flying Fish Cove, Cocos  Islands: population 593 (30 Jun 2020); area 14 km2; capital West Island, Curaçao: population 158,006 (1 Jan 2026); area 444 km2; capital Willemstad, Hong Kong: population 7,518,300 (30 Jun 2026); area 1,114 km2, Macau: population 688,000 (30 Sep 2026); area 33 km2, Saint Helena: population 5,651 (1 Jul 2021); area 394 km2; capital Jamestown, Tristan da Cunha: capital Edinburgh of the Seven Seas (+6 more)

## Knowledge Gaps
- **283 isolated node(s):** `Sheet: Sources`, `Source for Population: https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population (retrieved 2026-12-08)`, `Source for Area: https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_area (retrieved 2026-12-08)`, `Source for Info: https://en.wikipedia.org/wiki/List_of_national_capitals (retrieved 2026-12-08)`, `India: population 1,429,404,000 (1 Jul 2026); area 3,287,263 km2; Asia; capital New Delhi` (+278 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 289 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Continent: Europe` connect `Europe: Russia, Germany +52` to `Asia: India, China +52`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **What connects `Sheet: Sources`, `Source for Population: https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population (retrieved 2026-12-08)`, `Source for Area: https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_area (retrieved 2026-12-08)` to the rest of the system?**
  _283 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Africa: Nigeria, Democratic Republic of the Congo +56` be split into smaller, more focused modules?**
  _Cohesion score 0.03389830508474576 - nodes in this community are weakly interconnected._
- **Should `Asia: India, China +52` be split into smaller, more focused modules?**
  _Cohesion score 0.03636363636363636 - nodes in this community are weakly interconnected._
- **Should `Europe: Russia, Germany +52` be split into smaller, more focused modules?**
  _Cohesion score 0.03636363636363636 - nodes in this community are weakly interconnected._
- **Should `North America: United States, Mexico +39` be split into smaller, more focused modules?**
  _Cohesion score 0.047619047619047616 - nodes in this community are weakly interconnected._
- **Should `No continent listed: Adélie Land, Antarctica +25` be split into smaller, more focused modules?**
  _Cohesion score 0.06896551724137931 - nodes in this community are weakly interconnected._

## Extraction method

Semantic extraction was done inline by the host agent (SKILL.md: 'extract those inline yourself') with `graphify_rowlevel.py`. It creates one node per table row of graphify's converted markdown, and every edge is EXTRACTED with its line number. No LLM tokens were used. The earlier LLM-subagent build (about 40 summary nodes) is kept in `..\graph-v1-llm-summary\`.
