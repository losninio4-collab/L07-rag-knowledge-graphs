# Step 4 checkpoint: 3 numbers checked against Wikipedia (2026-12-08)

The live Wikipedia table rows were fetched again and compared with the Excel files.

| value | Excel | Wikipedia (live) | page | match |
|---|---:|---:|---|:---:|
| Israel population | 10,310,300 (31 Oct 2026) | 10,310,300 (31 Oct 2026) | List_of_countries_and_dependencies_by_population | ✓ |
| Sweden total area | 450,295 km² | 450,295 km² | List_of_countries_and_dependencies_by_area | ✓ |
| Sweden Nobel laureates | 34 | 34 | List_of_Nobel_laureates_by_country | ✓ |

Other step 4 checks:
- Both files have 4 sheets, and each sheet is a named Excel table (tblPopulation, tblArea, tblInfo, tblSources / tblByCountry, tblLaureates, tblByCategory, tblSources).
- Of the 83 countries in ByCountry, 80 match the Info sheet exactly. The 3 that don't are Hong Kong, Tibet and Yugoslavia: one historical state and two non-sovereign entities.
