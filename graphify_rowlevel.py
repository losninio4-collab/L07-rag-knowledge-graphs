"""Run the graphify pipeline (SKILL.md steps 1-9) on kg-a or kg-b with a ROW-LEVEL semantic extraction.

Why: the default /graphify run gave each workbook to one LLM subagent, which summarised ~800 table
rows into ~40 concept nodes. Most countries, populations and laureate counts were lost (see
tokens.md). SKILL.md lets the host agent do the semantic extraction "inline" when it does not
dispatch subagents. Here the host does it deterministically: one node per table row, every node
and edge EXTRACTED and pointing at its exact line in graphify's own converted markdown.

Everything else is graphify's own code: detect, AST extraction of the .py file, build, cluster,
report, health check, HTML export, manifest and cost.json.

Usage (run with graphify's interpreter, from the kg folder):
    <graphify python> ..\\graphify_rowlevel.py a      # inside kg-a
    <graphify python> ..\\graphify_rowlevel.py b      # inside kg-b
"""
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from graphify.analyze import god_nodes, suggest_questions, surprising_connections
from graphify.build import build_from_json
from graphify.cluster import cluster, score_all
from graphify.detect import detect, save_manifest
from graphify.diagnostics import diagnose_extraction, format_diagnostic_report
from graphify.export import to_json
from graphify.extract import collect_files, extract
from graphify.report import generate

WHICH = sys.argv[1]
ROOT = Path.cwd().resolve()
OUT = ROOT / "graphify-out"
OUT.mkdir(exist_ok=True)
(OUT / ".graphify_python").write_text(sys.executable, encoding="utf-8")
(OUT / ".graphify_root").write_text(str(ROOT), encoding="utf-8")

# ---------------- Step 2: detect (graphify converts the .xlsx to markdown here)
det = detect(ROOT)
docs = det["files"].get("document", [])
code = det["files"].get("code", [])
print(f"Corpus: {det['total_files']} files · ~{det['total_words']:,} words "
      f"(code {len(code)}, docs {len(docs)})")
md_path = next(Path(p) for p in docs if p.endswith(".md") and "converted" in p)
SRC = str(md_path)                                   # FILE_LIST path verbatim (absolute)
lines = md_path.read_text(encoding="utf-8").splitlines()
STEM = re.sub(r"[^0-9a-z]+", "_", str(md_path.relative_to(ROOT).with_suffix("")).lower()).strip("_")


def nid(*parts):
    ent = "_".join(re.sub(r"[^\w]+", "_", str(p).casefold()).strip("_") for p in parts)
    return f"{STEM}_{ent}"


def sheets():
    """yield (sheet_name, header, [(line_no, row_dict)])"""
    cur, header, rows, out = None, None, [], []
    for i, ln in enumerate(lines, 1):
        m = re.match(r"^## Sheet: (.+)$", ln)
        if m:
            if cur:
                out.append((cur, header, rows))
            cur, header, rows = m.group(1).strip(), None, []
            continue
        if cur and ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if header is None:
                header = cells
            elif set("".join(cells)) <= set("-: "):
                continue
            else:
                rows.append((i, dict(zip(header, cells))))
    if cur:
        out.append((cur, header, rows))
    return {s: (h, r) for s, h, r in out}


S = sheets()
nodes, edges, seen = [], [], set()


def node(i, label, ftype="document", loc=None, **attrs):
    if i in seen:
        return i
    seen.add(i)
    n = {"id": i, "label": label, "file_type": ftype, "source_file": SRC,
         "source_location": loc, "source_url": None, "captured_at": None,
         "author": None, "contributor": None}
    n.update({k: v for k, v in attrs.items() if v not in (None, "")})
    nodes.append(n)
    return i


def edge(a, b, rel, loc=None):
    edges.append({"source": a, "target": b, "relation": rel, "confidence": "EXTRACTED",
                  "confidence_score": 1.0, "source_file": SRC, "source_location": loc, "weight": 1.0})


def num(s):
    try:
        f = float(str(s).replace(",", ""))
        return int(f) if f.is_integer() else f
    except ValueError:
        return None


sheet_line = {s: next(i for i, l in enumerate(lines, 1) if l == f"## Sheet: {s}") for s in S}
wb_name = "countries.xlsx" if WHICH == "a" else "nobel.xlsx"
wb = node(nid("workbook"), f"Workbook {wb_name}", loc="L1")
for s in S:
    node(nid("sheet", s), f"Sheet: {s}", loc=f"L{sheet_line[s]}")
    edge(wb, nid("sheet", s), "contains", f"L{sheet_line[s]}")
for ln, r in S["Sources"][1]:
    src = node(nid("source", r["Sheet"]), f"Source for {r['Sheet']}: {r['URL']} (retrieved {r['Retrieved']})",
               loc=f"L{ln}", url=r["URL"], retrieved=r["Retrieved"])
    edge(nid("sheet", r["Sheet"]), src, "cites", f"L{ln}")

if WHICH == "a":
    country = defaultdict(dict)                      # name -> merged facts with line refs
    for ln, r in S["Population"][1]:
        country[r["Country"]].update(population=num(r["Population"]), pop_date=r["Date"], pop_line=ln)
    for ln, r in S["Area"][1]:
        country[r["Country"]].update(area_km2=num(r["Area_km2"]), area_line=ln)
    for ln, r in S["Info"][1]:
        country[r["Country"]].update(continent=r.get("Continent") or None,
                                     capital=r.get("Capital") or None, info_line=ln)
    for name, f in country.items():
        parts = []
        if f.get("population") is not None:
            parts.append(f"population {f['population']:,} ({f['pop_date']})")
        if f.get("area_km2") is not None:
            parts.append(f"area {f['area_km2']:,} km2")
        if f.get("continent"):
            parts.append(f["continent"])
        if f.get("capital"):
            parts.append(f"capital {f['capital']}")
        locs = [f"L{f[k]}" for k in ("pop_line", "area_line", "info_line") if k in f]
        c = node(nid("country", name), f"{name}: " + "; ".join(parts) if parts else name,
                 loc=",".join(locs), country=name, population=f.get("population"),
                 population_date=f.get("pop_date"), area_km2=f.get("area_km2"),
                 continent=f.get("continent"), capital=f.get("capital"))
        # v3: a country's sheet rows are kept as provenance (source_location = its lines in
        # Population/Area/Info) instead of 3 "has_row" edges per country. Those edges turned the
        # three sheets into giant hubs that dominated the layout and the BFS. Only a country with
        # no continent gets a row edge, so it is not left isolated.
        if not f.get("continent"):
            for sheet_name, key in (("Population", "pop_line"), ("Area", "area_line"), ("Info", "info_line")):
                if key in f:
                    edge(nid("sheet", sheet_name), c, "has_row", f"L{f[key]}")
                    break
        if f.get("continent"):
            for cont in re.split(r"\s*/\s*|\s+and\s+", f["continent"]):
                k = node(nid("continent", cont), f"Continent: {cont}", "concept")
                edge(c, k, "located_in", f"L{f['info_line']}")
    labels_hint = "continent"
else:
    for ln, r in S["ByCategory"][1]:
        node(nid("category", r["Category"]), f"{r['Category']}: {int(num(r['Count'])):,} laureates (all years)",
             "concept", f"L{ln}", category=r["Category"], count=num(r["Count"]))
        edge(nid("sheet", "ByCategory"), nid("category", r["Category"]), "has_row", f"L{ln}")
    for ln, r in S["ByCountry"][1]:
        c = node(nid("country", r["Country"]), f"{r['Country']}: {int(num(r['Laureates']))} Nobel laureates (all years)",
                 loc=f"L{ln}", country=r["Country"], laureates=num(r["Laureates"]))
        edge(nid("sheet", "ByCountry"), c, "has_row", f"L{ln}")
    CAT_ALIAS = {"Economics": "Economic Sciences", "Medicine": "Physiology or Medicine"}
    for ln, r in S["Laureates"][1]:
        cat = CAT_ALIAS.get(r["Category"], r["Category"])
        p = node(nid("laureate", r["Name"], r["Year"], cat), f"{r['Name']} ({cat} {r['Year']})",
                 loc=f"L{ln}", name=r["Name"], year=num(r["Year"]), category=cat)
        # v3: no Laureates-sheet -> laureate edge (provenance stays in source_location); the
        # meaningful edges are laureate -> country and laureate -> category.
        c = node(nid("country", r["Country"]), f"{r['Country']} (laureate country)",
                 loc=f"L{ln}", country=r["Country"])
        edge(p, c, "credited_to", f"L{ln}")
        k = nid("category", cat)
        if k not in seen:
            node(k, f"{cat}", "concept", f"L{ln}", category=cat)
        edge(p, k, "awarded_in", f"L{ln}")
    labels_hint = "country"

semantic = {"nodes": nodes, "edges": edges, "hyperedges": [], "input_tokens": 0, "output_tokens": 0,
            "coverage": {SRC: len(lines)}}
for n in semantic["nodes"]:
    n["_origin"] = "semantic"
for e in semantic["edges"]:
    e["_origin"] = "semantic"
print(f"Row-level extraction: {len(nodes)} nodes, {len(edges)} edges from {len(lines)} lines (coverage 100%)")

# ---------------- Part A: AST for the build script, Part C: merge
code_files = []
for f in code:
    code_files.extend(collect_files(Path(f)) if Path(f).is_dir() else [Path(f)])
ast = extract(code_files, cache_root=ROOT, root=ROOT) if code_files else {"nodes": [], "edges": []}
seen_ids = {n["id"] for n in ast["nodes"]}
merged = {"nodes": list(ast["nodes"]) + [n for n in nodes if n["id"] not in seen_ids],
          "edges": ast["edges"] + edges, "hyperedges": [], "input_tokens": 0, "output_tokens": 0}
print(f"Merged: {len(merged['nodes'])} nodes ({len(ast['nodes'])} AST + {len(nodes)} semantic)")

# ---------------- Step 4: build, cluster, analyse, export
G = build_from_json(merged, root=str(ROOT), directed=False)
communities = cluster(G)
cohesion = score_all(G, communities)


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def label_for(members):
    """Name a community after what is actually in it (largest members first)."""
    attrs = [G.nodes[m] for m in members if m in G.nodes]
    if any(a.get("file_type") == "code" for a in attrs) and \
            sum(a.get("file_type") == "code" for a in attrs) >= len(attrs) / 2:
        return "Build script"
    if WHICH == "a":
        ctry = sorted((a for a in attrs if a.get("country")), key=lambda a: -_num(a.get("population")))
        conts = Counter(a.get("continent") for a in ctry if a.get("continent"))
        if ctry:
            top = ", ".join(a["country"] for a in ctry[:2])
            where = conts.most_common(1)[0][0] if conts else "No continent listed"
            return f"{where}: {top}" + (f" +{len(ctry) - 2}" if len(ctry) > 2 else "")
    else:
        ctry = sorted((a for a in attrs if a.get("laureates") is not None),
                      key=lambda a: -_num(a.get("laureates")))
        cats = Counter(a.get("category") for a in attrs if a.get("year"))
        if ctry:
            top = " & ".join(a["country"] for a in ctry[:2])
            more = f" +{len(ctry) - 2}" if len(ctry) > 2 else ""
            cat = f" · mostly {cats.most_common(1)[0][0]}" if cats else ""
            return f"{top}{more}{cat}"
        if cats:
            return f"{cats.most_common(1)[0][0]} laureates"
    return "Workbook structure"


labels = {}
for cid, members in communities.items():
    base, k = label_for(members), 2
    lab = base
    while lab in labels.values():
        lab, k = f"{base} ({k})", k + 1
    labels[cid] = lab

gods = god_nodes(G)
surprises = surprising_connections(G, communities)
questions = suggest_questions(G, communities, labels)
tokens = {"input": 0, "output": 0}
if not to_json(G, communities, str(OUT / "graph.json"), force=True, community_labels=labels):
    raise SystemExit("graph.json not written")
report = generate(G, communities, cohesion, labels, gods, surprises, det, tokens, str(ROOT),
                  suggested_questions=questions)
note = ("\n\n## Extraction method\n\nSemantic extraction was done inline by the host agent "
        "(SKILL.md: 'extract those inline yourself') with `graphify_rowlevel.py`. It creates one node "
        "per table row of graphify's converted markdown, and every edge is EXTRACTED with its line number. "
        "No LLM tokens were used. The earlier LLM-subagent build (about 40 summary nodes) is kept in "
        "`..\\graph-v1-llm-summary\\`.\n")
(OUT / "GRAPH_REPORT.md").write_text(report + note, encoding="utf-8")
(OUT / ".graphify_labels.json").write_text(json.dumps({str(k): v for k, v in labels.items()}), encoding="utf-8")
print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, {len(communities)} communities")

# ---------------- Step 4.5: health check
summary = diagnose_extraction(merged, directed=False, root=str(ROOT))
print(format_diagnostic_report(summary).splitlines()[0])

# ---------------- Step 6: HTML
subprocess.run(["graphify", "export", "html"], check=False, shell=True)

# ---------------- Step 9: manifest + cost tracker
save_manifest(det["files"], root=str(ROOT))
cost_path = OUT / "cost.json"
cost = json.loads(cost_path.read_text(encoding="utf-8")) if cost_path.exists() else \
    {"runs": [], "total_input_tokens": 0, "total_output_tokens": 0}
cost["runs"].append({"date": datetime.now(timezone.utc).isoformat(), "input_tokens": 0, "output_tokens": 0,
                     "files": det["total_files"], "method": "row-level inline extraction (no LLM)"})
cost_path.write_text(json.dumps(cost, indent=2), encoding="utf-8")
print("God nodes:", ", ".join(g["label"] if isinstance(g, dict) else str(g) for g in gods[:8]))
print("Communities:", list(labels.values()))
