"""Build nobel.xlsx from English Wikipedia. Country names match ../kg-a/countries.xlsx (Info)."""
import io
import re
import datetime as dt

import pandas as pd
import requests
from lxml import html as LH
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36 L07-course-script"}
BASE = "https://en.wikipedia.org/wiki/"
TODAY = dt.date.today()
BY_COUNTRY_URL = BASE + "List_of_Nobel_laureates_by_country"
ALL_URL = BASE + "List_of_Nobel_laureates"

# canonical names from kg-a
info = pd.read_excel("../kg-a/countries.xlsx", sheet_name="Info")
canon = set(info.Country.dropna())

# Wikipedia (Nobel page) name -> name used in countries.xlsx
ALIASES = {
    "China, People's Republic of": "China",
    "People's Republic of China": "China",
    "China, Republic of": "Taiwan",
    "Republic of China": "Taiwan",
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Democratic Republic of the Congo": "Democratic Republic of the Congo",
    "Myanmar": "Myanmar",
    "Russia and Soviet Union": "Russia",
    "Russia/ USSR": "Russia",
    "Russia/USSR": "Russia",
    "Russia": "Russia",
    "Czechia": "Czech Republic",
}


def to_canon(name):
    name = re.sub(r"\[.*?\]", "", str(name)).replace(" ", " ").strip()
    name = re.sub(r"\s*\(.*?\)\s*", " ", name).strip()
    if name in canon:
        return name
    a = ALIASES.get(name)
    if a and a in canon:
        return a
    return name  # keep Wikipedia name (e.g. historical states) - reported below


def write_table(wb, sheet, tbl, df):
    ws = wb.create_sheet(sheet)
    ws.append(list(df.columns))
    for rec in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in rec])
    ref = f"A1:{chr(64 + len(df.columns))}{len(df) + 1}"
    t = Table(displayName=tbl, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)
    for i, c in enumerate(df.columns):
        ws.column_dimensions[chr(65 + i)].width = max(12, min(45, len(c) + 20))


# ---------- page 1: by country
page = requests.get(BY_COUNTRY_URL, headers=UA, timeout=60).text
tabs = pd.read_html(io.StringIO(page))
summary = next(t for t in tabs if "Country" in t.columns and len(t) > 50)
summary = summary.dropna(how="all")
lcol = [c for c in summary.columns if c != "Country"][0]
by_country = pd.DataFrame({
    "Country": summary["Country"].map(to_canon),
    # "426 (429)[Note 1]" -> 426 laureates (number of prizes in parentheses is ignored)
    "Laureates": summary[lcol].astype(str).str.extract(r"^\s*(\d+)")[0].astype(int),
}).groupby("Country", as_index=False, sort=False)["Laureates"].sum()
by_country = by_country.sort_values("Laureates", ascending=False, kind="stable")

# per-country lists: <h3 id=Country> ... <ol><li>Name, notes..., Category, Year</li>
doc = LH.fromstring(page)
rows = []
for sec in doc.xpath("//section[.//h3]"):
    h3 = sec.xpath("./div/h3")
    if not h3:
        continue
    country = to_canon(h3[0].text_content())
    for li in sec.xpath("./ol/li | ./ul/li"):
        text = re.sub(r"\[.*?\]", "", li.text_content()).strip()
        parts = [p.strip() for p in text.split(",")]
        m = re.match(r"^(\d{4})", parts[-1]) if parts else None
        if not m or len(parts) < 3:
            continue
        year = int(m.group(1))
        if year < 2000:
            continue
        rows.append({"Name": parts[0].rstrip("*† ").strip(), "Year": year, "Category": parts[-2], "Country": country})
laureates = (pd.DataFrame(rows).drop_duplicates()
             .sort_values(["Year", "Category", "Name"], ascending=[False, True, True]))

# ---------- page 2: all laureates -> count by category (all years)
t = pd.read_html(io.StringIO(requests.get(ALL_URL, headers=UA, timeout=60).text))[0]
t.columns = [re.sub(r"\s*\[.*", "", str(c)).strip() for c in t.columns]
counts = {}
for cat in [c for c in t.columns if c != "Year"]:
    n = 0
    for cell in t[cat].dropna().astype(str):
        cell = re.sub(r"\[.*?\]", "", cell).strip()
        if cell in ("", "—", "-", "nan") or cell.lower().startswith("not awarded") \
                or cell.lower().startswith("none"):
            continue
        n += len([x for x in cell.split(";") if x.strip()])
    counts[cat] = n
by_category = pd.DataFrame({"Category": list(counts), "Count": list(counts.values())})

sources = pd.DataFrame([
    {"Sheet": "ByCountry", "URL": BY_COUNTRY_URL, "Retrieved": TODAY.isoformat()},
    {"Sheet": "Laureates", "URL": BY_COUNTRY_URL + " (per-country lists, years 2000-"
                                  f"{TODAY.year}; a laureate credited to two countries has one row per country)",
     "Retrieved": TODAY.isoformat()},
    {"Sheet": "ByCategory", "URL": ALL_URL + " (all years; one count per named laureate/organisation)",
     "Retrieved": TODAY.isoformat()},
])

wb = Workbook()
wb.remove(wb.active)
write_table(wb, "ByCountry", "tblByCountry", by_country)
write_table(wb, "Laureates", "tblLaureates", laureates)
write_table(wb, "ByCategory", "tblByCategory", by_category)
write_table(wb, "Sources", "tblSources", sources)
wb.save("nobel.xlsx")

for n, df in [("ByCountry", by_country), ("Laureates", laureates),
              ("ByCategory", by_category), ("Sources", sources)]:
    print(f"{n}: {len(df)} rows")
print("ByCountry names not in countries.xlsx Info:", sorted(set(by_country.Country) - canon))
print("Laureates country names not in Info:", sorted(set(laureates.Country) - canon))
print(by_category.to_string(index=False))
