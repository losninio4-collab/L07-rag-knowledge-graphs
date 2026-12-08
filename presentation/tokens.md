# tokens.md: direct read vs knowledge graph (step 11)

Sources: `measure.md`, `kg-a\graphify-out\cost.json`, `kg-b\graphify-out\cost.json`, and the build logs in `logs\`.

## Build cost

| build | how the semantic step was done | nodes (kg-a / kg-b) | build cost |
|---|---|---|---:|
| **v1** (`graph-v1-llm-summary\`) | the standard `/graphify .`: one LLM subagent read each workbook | 43 / 42 | **124,503 tokens** (63,512 + 60,991 from `cost.json`; the full sessions cost about $1.45 + $1.58) |
| **v3** (current `graphify-out\`) | `scripts\graphify_rowlevel.py`: graphify's library pipeline (detect → xlsx conversion → AST → build → cluster → report → HTML → manifest), but the semantic step is a **deterministic parse** of graphify's converted markdown: one node per table row, every edge EXTRACTED with its line number. **This deviates from SKILL.md**, which tells Claude Code to use LLM subagents. We chose it because v1 lost the data. | 314 / 434 | **0 LLM tokens per build**, plus a one-time, **unmeasured** cost for the agent to write the script |

v1 lost the data. The LLM turned about 800 table rows into roughly 40 summary concepts, so the v1 graphs could not answer the question at all.

## Cost per question (v3 graphs)

| method | cost per question (tokens) | session cost (USD) | answer (full / partial) |
|---|---:|---:|---|
| Direct read of both Excel files: global question | **2,500** | $0.082 | full |
| Query both graphs: global question | 6,628 | $0.122 | full, but only because the agent fell back to **scanning the whole `graph.json`** after the query was truncated |
| Query both graphs with `--budget 4000`: global question | 9,231 | $0.138 | full, with the same fallback |
| Direct read: local question (Israel) | 2,420 | $0.084 | full |
| Graph `explain` on both graphs: local question (Israel) | **1,115** | $0.037 | full, identical |
| Building both graphs, one time | v1: 124,503 · v3: 0 LLM | v1: $3.03 | — |

**How to read the numbers:**
- "Cost per question" is the growth of the context window, measured as described in `measure.md`.
- "Session cost" is the total that `claude -p` reported for the whole run. It includes prompt-cache effects, so it is noisier. For example, the same local direct read cost $0.205 in the v2 round.
- The v1 build figure (124,503) is the extraction subagents' input tokens from `cost.json`. The full build sessions also used about 0.7 to 0.9 M cache-read tokens each. The dollar figure ($1.45 + $1.58) is the like-for-like comparison.
- **Every row was measured once (n = 1)**, so treat differences of a few hundred tokens as noise.

## Break-even

The formula is: break-even = build cost ÷ (direct cost per question − graph cost per question).

- **Global question:** the denominator is 2,500 − 6,628 = −4,128 (or −6,731 with `--budget 4000`). It is negative, so there is **no break-even with any build**: every graph question costs more than reading the files directly.
- **Local question:** the graph saves 2,420 − 1,115 = **1,305 tokens per question**.
  - With the v1 LLM build: 124,503 ÷ 1,305 ≈ **96 questions**. From question 96 on, "build both graphs + graph queries" is cheaper. But the v1 graph could not answer this question, so in practice it never pays back.
  - **In dollars:** $3.03 ÷ ($0.084 − $0.037) ≈ **65 questions**.
  - With the v3 row-level build (0 LLM tokens per build): the graph is cheaper from the first question, **if** the one-time agent work of writing the script is ignored. We did not measure that cost, so this result is optimistic.
  - **Caveat:** we chose the local question ourselves. It needs exactly one neighbourhood in each graph, which suits v3's shape: facts live in node labels and kg-a is mostly `country → continent` edges. A harder relational question would test the graph more fairly.

## Correctness, not just price

1. **A graph query returns a budgeted subgraph.** For a question that needs *every* row, the subgraph is truncated. With v3, the agent saw the truncation warning and read the whole `graph.json` instead. That is correct, but at that point it is no longer graph retrieval, just a more expensive direct read. With the earlier hub graph (v2), the same prompt produced a **confident but wrong** top 5 (Faroe Islands and Saint Lucia were cut). Cost and correctness must be measured together.
2. **An LLM-built graph can silently lose data** (v1: 5 of 83 countries). Always check a graph against its source before trusting it.
3. **Data definitions matter more than the method.** Wikipedia credits Niels Finsen to the Faroe Islands, Iceland *and* Denmark, and Anne Carson to Canada and Iceland. Every method inherits this, and it inflates "per million" for tiny countries. Whether a territory such as the Faroe Islands counts as a "country" is a research decision to document, not to fix silently.

## When would we build a graph? (3 sentences)

We would build a knowledge graph when the corpus is large, unstructured text, such as thousands of committee protocols, papers or emails, that does not fit in the context. It pays off when we expect many **local, relational** questions ("what is connected to X?", "what links A to B?"), because a small subgraph replaces reading everything and the one-time build cost is spread over many cheap queries. For **global aggregate** questions over clean tables, like this ranking, we read the files directly with code, because it is cheaper and complete.
