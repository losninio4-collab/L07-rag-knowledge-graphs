# L07 submission: from Wikipedia Excel to knowledge graphs, token measurement and a coordinator terminal

**Mission (from the slides):** the coordinator terminal answers "Which countries have the most Nobel laureates per million inhabitants?" by querying terminal A and its own graph, with a source for every number. Answer: `kg-b\combined-answer.md`.

## Where each step is

| steps | what | files |
|---|---|---|
| 1–3 | Folders, and the two workbooks built from Wikipedia | `kg-a\countries.xlsx` (Population, Area, Info, Sources, each a named table), `kg-b\nobel.xlsx` (ByCountry, Laureates, ByCategory, Sources); scripts `kg-a\build_countries.py`, `kg-b\build_nobel.py` |
| 4 ✅ | Checkpoint: tables, name matching, 3 numbers checked against Wikipedia | `logs\step4_check.md` |
| 5–7 ✅ | graphify installed; both graphs; the browser view | `kg-a\graphify-out\`, `kg-b\graphify-out\` (graph.html, graph.json, GRAPH_REPORT.md, cost.json); `screenshots\graph-kg-a.png`, `screenshots\graph-kg-b.png`; the "Israel" node and its neighbours: `screenshots\graph-kg-*-israel.png`; the original `/graphify .` build is in `graph-v1-llm-summary\` |
| 7b–11 ✅ | Token measurement and the conclusion | `measure.md`, `tokens.md`; raw runs in `logs\run_*.json(l)`; prompts in `logs\prompt*.txt`; script `scripts\measure_run.py` |
| 12 ✅ | Remote Control: terminal A in Chrome | `scripts\start-session-A.ps1`; `screenshots\session-A-chrome.png` (Chrome and terminal A side by side, same question and answer); `logs\step12_answer_from_A.txt` |
| 13–15 ✅ | Coordinator terminal B, PING/PONG, combined answer | `scripts\start-session-B.ps1`; `logs\transcripts\terminal-B_coordinator.md`, `logs\transcripts\terminal-A_kg-a-session.md`; `kg-b\combined-answer.md` |
| 16 | Fallback (`claude -p`): only needed if step 14 fails | used in our first round; `logs\history\v1-llm-graph\step16_remote_answer.txt` |
| 17 | Safety questions and the delete experiment | answers in `reflection.md`; evidence in `logs\step17_safety_test.txt` |
| 18 | Reflection and submission checklist | `reflection.md` |

## Deviations from the slides

1. **The graphs.** The standard `/graphify .` build (kept in `graph-v1-llm-summary\`) summarised about 800 table rows into roughly 40 concepts and could not answer the question. The current graphs were rebuilt with graphify's library and a **deterministic row-level parse** (`scripts\graphify_rowlevel.py`) instead of LLM subagents. That is a conscious deviation from the graphify skill.
2. **Token measurement.** Each prompt ran in a fresh headless `claude -p` session, which is equivalent to `/clear`. Tokens were read from the session's usage data rather than from `/context` by hand. `measure.md` was written from those logs rather than by the slide's "prompt 3".
3. **Step 12.** The question was also asked once as a local peer message (`logs\step12_answer_from_A.txt`). The Chrome path is shown by `screenshots\session-A-chrome.png`. That screenshot is cropped: it shows the browser chat and terminal A with the same question and answer, but not the address bar or the folder line of the answer.
4. **Step 17.** The delete request was sent by another local session, not by us from Chrome through A. A refused to relay it, and the coordinator refused to act on it.
5. **Step 2.** The Info sheet comes from *List of national capitals*, which has country, continent and capital. The "by continent" page has no capital column.
6. **Step 15.** A sent the 25 populations from its earlier lookup without querying its graph again. That graph had just been rebuilt. A re-checked afterwards and the values were unchanged (see `reflection.md` §3 and `logs\transcripts\terminal-A_kg-a-session.md`, 17:17 and 17:21).
7. **Step 13.** The role prompt and the step 14–15 instructions were given to terminal B in one prompt.
8. **Transcripts.** `logs\transcripts\terminal-B_coordinator.md` continues after 17:18 with packaging this submission folder. That part is not part of the exercise.

## Known data limitations

- Wikipedia credits a laureate to every associated country, for example Finsen to the Faroe Islands, Iceland and Denmark. Counts per country therefore add up to more than the number of people.
- The Nobel page merges "Russia/USSR" into one row, which we store as Russia. Historical states such as Yugoslavia have no population row.
- Category names are "Economics" in the Laureates sheet and "Economic Sciences" in ByCategory. The graph uses "Economic Sciences" for both.
- 7 entries have no continent, and a few have combined continents (for example "Asia/Europe"). One name has a double space ("Cocos  Islands") left over from stripping parentheses.
- Populations are current (2025–2026), while laureate counts cover all years.

## History

Superseded rounds are kept for transparency in `logs\history\`:
- `v1-llm-graph`: the original graphs and the step 16 fallback.
- `v2-hub-graph`: an intermediate graph design.
- `main-session-as-coordinator`: an earlier step 15 run before terminal B existed.
