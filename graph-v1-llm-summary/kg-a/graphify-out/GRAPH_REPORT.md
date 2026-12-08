# Graph Report - kg-a  (2026-12-08)

## Corpus Check
- Corpus is ~6,558 words - fits in a single context window. You may not need a graph.

## Summary
- 43 nodes · 68 edges · 8 communities (4 shown, 4 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.87)
- Token cost: 63,512 input · 0 output

## Community Hubs (Navigation)
- Population & Asia-Pacific
- Workbook Builder Script
- Area & Europe
- Info Sheet & Americas/Africa
- Dataset Sources & Quality
- Data Cleaning Helpers
- Wikipedia Table Fetching
- Antarctic Claims

## God Nodes (most connected - your core abstractions)
1. `Info Sheet (Country, Continent, Capital)` - 14 edges
2. `Area Sheet (Country, Area_km2)` - 9 edges
3. `Population Sheet (Country, Population, Date)` - 8 edges
4. `Countries Dataset (countries.xlsx)` - 5 edges
5. `Europe` - 5 edges
6. `get_tables()` - 4 edges
7. `Sources Sheet (Sheet, URL, Retrieved)` - 4 edges
8. `Transcontinental Countries (Asia/Europe: Azerbaijan, Georgia, Armenia, Abkhazia, South Ossetia)` - 4 edges
9. `Asia` - 4 edges
10. `clean_name()` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Population Sheet (Country, Population, Date)` --shares_data_with--> `Area Sheet (Country, Area_km2)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 2_
- `Population Sheet (Country, Population, Date)` --shares_data_with--> `Info Sheet (Country, Continent, Capital)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 0 → community 3_
- `Area Sheet (Country, Area_km2)` --shares_data_with--> `Info Sheet (Country, Continent, Capital)`  [INFERRED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 2 → community 3_
- `get_tables()` --calls--> `pandas`  [EXTRACTED]
  build_countries.py →   _Bridges community 6 → community 5_
- `Countries Dataset (countries.xlsx)` --references--> `Area Sheet (Country, Area_km2)`  [EXTRACTED]
  graphify-out/converted/countries_22812207.md → graphify-out/converted/countries_22812207.md  _Bridges community 4 → community 2_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Each data sheet sourced from a Wikipedia list (retrieved 2026-12-08)** — graphify_out_converted_countries_22812207_sources_sheet, graphify_out_converted_countries_22812207_wikipedia_list_by_population, graphify_out_converted_countries_22812207_wikipedia_list_by_area, graphify_out_converted_countries_22812207_wikipedia_list_of_national_capitals [EXTRACTED 1.00]
- **Data sheets joined on Country key** — graphify_out_converted_countries_22812207_population_sheet, graphify_out_converted_countries_22812207_area_sheet, graphify_out_converted_countries_22812207_info_sheet [INFERRED 0.95]
- **Continent classification used in Info sheet** — graphify_out_converted_countries_22812207_continent_africa, graphify_out_converted_countries_22812207_continent_asia, graphify_out_converted_countries_22812207_continent_europe, graphify_out_converted_countries_22812207_continent_north_america, graphify_out_converted_countries_22812207_continent_south_america, graphify_out_converted_countries_22812207_continent_oceania, graphify_out_converted_countries_22812207_continent_antarctica [EXTRACTED 1.00]

## Communities (8 total, 4 thin omitted)

### Community 0 - "Population & Asia-Pacific"
Cohesion: 0.27
Nodes (10): China, Asia, Oceania, Dependent Territories (e.g. Greenland, Puerto Rico, Guam, Bermuda, Falkland Islands, Tokelau), India (most populous, 1,429,404,000), Partially Recognized / Disputed States (Kosovo, Taiwan, Palestine, Northern Cyprus, Transnistria, Abkhazia, South Ossetia, Somaliland, Western Sahara), Pitcairn Islands (least populous, 35), Population Sheet (Country, Population, Date) (+2 more)

### Community 2 - "Area & Europe"
Cohesion: 0.50
Nodes (5): Area Sheet (Country, Area_km2), Europe, European Union (capital Brussels), Russia (largest area, 17,098,246 km2), Vatican City (smallest area, 0.44 km2)

### Community 3 - "Info Sheet & Americas/Africa"
Cohesion: 0.40
Nodes (5): Africa, North America, South America, Info Sheet (Country, Continent, Capital), Countries with Multiple Capitals (South Africa, Bolivia, Netherlands, Malaysia, Sri Lanka, Benin, Indonesia, Yemen, Burundi)

### Community 4 - "Dataset Sources & Quality"
Cohesion: 0.40
Nodes (4): Countries Dataset (countries.xlsx), Sources Sheet (Sheet, URL, Retrieved), Wikipedia: List of countries and dependencies by area, Wikipedia: List of national capitals

## Knowledge Gaps
- **4 isolated node(s):** `Countries with Multiple Capitals (South Africa, Bolivia, Netherlands, Malaysia, Sri Lanka, Benin, Indonesia, Yemen, Burundi)`, `Africa`, `North America`, `South America`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 11 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Info Sheet (Country, Continent, Capital)` connect `Info Sheet & Americas/Africa` to `Population & Asia-Pacific`, `Area & Europe`, `Dataset Sources & Quality`, `Antarctic Claims`?**
  _High betweenness centrality (0.211) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Info Sheet (Country, Continent, Capital)` (e.g. with `Area Sheet (Country, Area_km2)` and `Population Sheet (Country, Population, Date)`) actually correct?**
  _`Info Sheet (Country, Continent, Capital)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Countries with Multiple Capitals (South Africa, Bolivia, Netherlands, Malaysia, Sri Lanka, Benin, Indonesia, Yemen, Burundi)`, `Africa`, `North America` to the rest of the system?**
  _4 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Area Sheet (Country, Area_km2)` connect `Area & Europe` to `Population & Asia-Pacific`, `Info Sheet & Americas/Africa`, `Dataset Sources & Quality`, `Antarctic Claims`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Area Sheet (Country, Area_km2)` (e.g. with `Info Sheet (Country, Continent, Capital)` and `Population Sheet (Country, Population, Date)`) actually correct?**
  _`Area Sheet (Country, Area_km2)` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Population Sheet (Country, Population, Date)` connect `Population & Asia-Pacific` to `Area & Europe`, `Info Sheet & Americas/Africa`, `Dataset Sources & Quality`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Population Sheet (Country, Population, Date)` (e.g. with `Area Sheet (Country, Area_km2)` and `Info Sheet (Country, Continent, Capital)`) actually correct?**
  _`Population Sheet (Country, Population, Date)` has 2 INFERRED edges - model-reasoned connections that need verification._