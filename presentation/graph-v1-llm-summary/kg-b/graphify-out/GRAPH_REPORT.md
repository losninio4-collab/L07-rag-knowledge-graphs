# Graph Report - kg-b  (2026-12-08)

## Corpus Check
- Corpus is ~5,846 words - fits in a single context window. You may not need a graph.

## Summary
- 42 nodes · 52 edges · 9 communities (6 shown, 3 thin omitted)
- Extraction: 87% EXTRACTED · 12% INFERRED · 2% AMBIGUOUS · INFERRED: 6 edges (avg confidence: 0.87)
- Token cost: 60,991 input · 0 output

## Community Hubs (Navigation)
- Prize Categories & Naming
- Chemistry Laureates
- Physics & AI Laureates
- Top Laureate Countries
- Laureates Sheet Data Quality
- Workbook Provenance
- Country Name Canonicalization
- Excel Table Writer

## God Nodes (most connected - your core abstractions)
1. `Sheet: ByCategory (counts per prize category)` - 9 edges
2. `Sheet: ByCountry (laureate counts per country)` - 8 edges
3. `Sheet: Laureates (2000-2026, Name/Year/Category/Country)` - 8 edges
4. `Chemistry (205 laureates)` - 6 edges
5. `Nobel Laureates Workbook (nobel.xlsx)` - 4 edges
6. `Sheet: Sources (provenance, retrieved 2026-12-08)` - 3 edges
7. `Wikipedia: List of Nobel laureates by country` - 3 edges
8. `Multi-country attribution (one row per credited country)` - 3 edges
9. `Physics (234 laureates)` - 3 edges
10. `Geoffrey Hinton (Physics 2024)` - 3 edges

## Surprising Connections (you probably didn't know these)
- `Sheet: ByCountry (laureate counts per country)` --shares_data_with--> `Sheet: Laureates (2000-2026, Name/Year/Category/Country)`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 4 → community 5_
- `Category naming inconsistency: Economics vs Economic Sciences` --references--> `Sheet: Laureates (2000-2026, Name/Year/Category/Country)`  [INFERRED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 5 → community 1_
- `Nobel Laureates Workbook (nobel.xlsx)` --references--> `Sheet: ByCategory (counts per prize category)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 6 → community 1_
- `Nobel Laureates Workbook (nobel.xlsx)` --references--> `Sheet: ByCountry (laureate counts per country)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 6 → community 4_
- `Nobel Laureates Workbook (nobel.xlsx)` --references--> `Sheet: Laureates (2000-2026, Name/Year/Category/Country)`  [EXTRACTED]
  graphify-out/converted/nobel_622da880.md → graphify-out/converted/nobel_622da880.md  _Bridges community 6 → community 5_

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **2024 AI-related Nobel prizes (Physics: Hinton, Hopfield; Chemistry: Hassabis, Jumper, Baker)** — graphify_out_converted_nobel_622da880_geoffrey_hinton, graphify_out_converted_nobel_622da880_john_hopfield, graphify_out_converted_nobel_622da880_demis_hassabis, graphify_out_converted_nobel_622da880_john_m_jumper, graphify_out_converted_nobel_622da880_david_baker [INFERRED 0.75]
- **Cross-sheet data quality caveats** — graphify_out_converted_nobel_622da880_dual_country_attribution, graphify_out_converted_nobel_622da880_category_naming_inconsistency, graphify_out_converted_nobel_622da880_brian_schmidt_duplicate, graphify_out_converted_nobel_622da880_k_barry_sharpless [INFERRED 0.75]

## Communities (9 total, 3 thin omitted)

### Community 1 - "Prize Categories & Naming"
Cohesion: 0.25
Nodes (8): Economic Sciences (101 laureates), Literature (126 laureates), Category naming inconsistency: Economics vs Economic Sciences, Peace (147 laureates), Physiology or Medicine (238 laureates), Organisational Peace laureates (Memorial, OPCW, Nihon Hidankyo, Tunisian Quartet, Centre for Civil Liberties), Sheet: ByCategory (counts per prize category), Wikipedia: List of Nobel laureates

### Community 2 - "Chemistry Laureates"
Cohesion: 0.40
Nodes (5): Chemistry (205 laureates), David Baker (Chemistry 2024), John M. Jumper (Chemistry 2024), K. Barry Sharpless (Chemistry 2001 and 2022, two-time laureate), Michael Levitt (Chemistry 2013, credited to 4 countries)

### Community 3 - "Physics & AI Laureates"
Cohesion: 0.40
Nodes (5): Physics (234 laureates), Demis Hassabis (Chemistry 2024), Geoffrey Hinton (Physics 2024), John Hopfield (Physics 2024), United Kingdom (143 laureates)

### Community 4 - "Top Laureate Countries"
Cohesion: 0.40
Nodes (5): France (78 laureates), Germany (116 laureates), Japan (34 laureates), Sheet: ByCountry (laureate counts per country), United States (426 laureates)

### Community 5 - "Laureates Sheet Data Quality"
Cohesion: 0.67
Nodes (3): Brian P. Schmidt / Brian Schmidt duplicate entry (Physics 2011), 2026 laureates (Kagan, Soai, Woodford, Hall, Carson, Pillay, Halzen, Nagel, Deisseroth, Hegemann), Sheet: Laureates (2000-2026, Name/Year/Category/Country)

### Community 6 - "Workbook Provenance"
Cohesion: 0.67
Nodes (3): Nobel Laureates Workbook (nobel.xlsx), Sheet: Sources (provenance, retrieved 2026-12-08), Wikipedia: List of Nobel laureates by country

## Ambiguous Edges - Review These
- `Multi-country attribution (one row per credited country)` → `Brian P. Schmidt / Brian Schmidt duplicate entry (Physics 2011)`  [AMBIGUOUS]
  graphify-out/converted/nobel_622da880.md · relation: conceptually_related_to

## Knowledge Gaps
- **12 isolated node(s):** `Physiology or Medicine (238 laureates)`, `Literature (126 laureates)`, `United States (426 laureates)`, `Germany (116 laureates)`, `France (78 laureates)` (+7 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 19 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Sheet: ByCategory (counts per prize category)` connect `Prize Categories & Naming` to `Chemistry Laureates`, `Physics & AI Laureates`, `Laureates Sheet Data Quality`, `Workbook Provenance`?**
  _High betweenness centrality (0.281) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Sheet: Laureates (2000-2026, Name/Year/Category/Country)` (e.g. with `Brian P. Schmidt / Brian Schmidt duplicate entry (Physics 2011)` and `Category naming inconsistency: Economics vs Economic Sciences`) actually correct?**
  _`Sheet: Laureates (2000-2026, Name/Year/Category/Country)` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Physiology or Medicine (238 laureates)`, `Literature (126 laureates)`, `United States (426 laureates)` to the rest of the system?**
  _12 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Sheet: Laureates (2000-2026, Name/Year/Category/Country)` connect `Laureates Sheet Data Quality` to `Prize Categories & Naming`, `Top Laureate Countries`, `Workbook Provenance`?**
  _High betweenness centrality (0.171) - this node is a cross-community bridge._
- **Why does `Sheet: ByCountry (laureate counts per country)` connect `Top Laureate Countries` to `Physics & AI Laureates`, `Laureates Sheet Data Quality`, `Workbook Provenance`?**
  _High betweenness centrality (0.152) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Multi-country attribution (one row per credited country)` and `Brian P. Schmidt / Brian Schmidt duplicate entry (Physics 2011)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._