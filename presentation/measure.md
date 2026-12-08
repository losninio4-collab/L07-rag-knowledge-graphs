# measure.md: token measurement (steps 7b–11)

Each row ran in its **own fresh, headless Claude Code session**, which is the same as `/clear`. All runs started from the `L07` folder with the same model, the same tools, and the prompts from the slides (`logs\prompt*.txt`).

- **לפני (before):** the context size of the first model request (system prompt, tools, skills and the prompt), which is what `/context` shows in an empty session.
- **אחרי (after):** the context size of the last request plus its answer, which is what `/context` shows at the end.
- **הפרש (difference):** אחרי − לפני, the cost of the question itself.

Raw logs: `logs\run_<row>.jsonl`. Summaries, including the session's dollar cost: `logs\run_<row>.json`. Script: `scripts\measure_run.py`. Each row was measured **once (n = 1)**.
Graphs measured: **v3** (the current `graphify-out\`, row-level). Earlier builds are in the history table below.

## Slide question (global: needs every row): "Which 5 countries have the most Nobel laureates per million inhabitants?"

| מדידה | לפני | אחרי | הפרש | answer | how the agent got it |
|---|---:|---:|---:|---|---|
| 9 · קריאה ישירה | 34,219 | 36,719 | **2,500** | full, correct | one Python script over both .xlsx files |
| 10 · דרך הגרף | 34,263 | 40,891 | **6,628** | full, correct | both `graphify query` outputs were **truncated** (default budget), so the agent **scanned all of `graph.json` with a script** |
| 10ב · דרך הגרף, `--budget 4000` | 34,277 | 43,508 | **9,231** | full, correct | still truncated at 4000, so again a full scan of `graph.json` |

Answer in every row: Faroe Islands 17.98 · Saint Lucia 10.86 · Iceland 7.54 · Sweden 3.20 · Switzerland 2.94 laureates per million.

## Local question (added for comparison): "Which laureates since 2000 are credited to Israel, and what are Israel's population and capital?"

| מדידה | לפני | אחרי | הפרש | answer |
|---|---:|---:|---:|---|
| 11א · קריאה ישירה | 34,224 | 36,644 | 2,420 | full: 10 laureates, 10,310,300, Jerusalem |
| 11ב · דרך הגרף (`graphify explain "Israel"` on both graphs) | 34,264 | 35,379 | **1,115** | full, identical to 11א |

## History: the same questions on earlier graph builds

| build | row | הפרש | answer |
|---|---|---:|---|
| v1: standard `/graphify .`, LLM summary, about 40 nodes per graph | 10 · דרך הגרף | 10,710 | **no answer** (5 laureate counts, 1 population in the graphs) |
| v1 | 9 · קריאה ישירה | 2,262 | full |
| v2: row-level, every row linked to its sheet (hub graph) | 10 · דרך הגרף | 7,274 | **partial and wrong**: the agent noticed the truncation and re-ran with a larger budget, but wrongly assumed the 58 countries returned were all of them, so it missed Faroe Islands and Saint Lucia |
| v2 | 10ב · `--budget 4000` | 13,936 | full |
| v2 | 11ב · local, via graph | 1,242 | full |

Logs: `logs\history\v1-llm-graph\`, `logs\history\v2-hub-graph\v2-measurements\`.
