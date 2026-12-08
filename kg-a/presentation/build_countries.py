"""Build countries.xlsx from English Wikipedia tables (no invented numbers)."""
import io
import re
import datetime as dt

import pandas as pd
import requests
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36 L07-course-script"}
BASE = "https://en.wikipedia.org/wiki/"
TODAY = dt.date.today().isoformat()


def get_tables(page):
    r = requests.get(BASE + page, headers=UA, timeout=60)
    r.raise_for_status()
    return pd.read_html(io.StringIO(r.text)), BASE + page


def flat(df):
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [" ".join(dict.fromkeys(str(c) for c in col if "Unnamed" not in str(c))).strip()
                      for col in df.columns]
    else:
        df.columns = [str(c) for c in df.columns]
    return df


def clean_name(s):
    if pd.isna(s):
        return None
    s = str(s)
    s = re.sub(r"\[.*?\]", "", s)          # footnotes
    s = re.sub(r"\(.*?\)", "", s)          # parentheses
    s = s.replace(" ", " ").strip(" *†‡")
    s = re.sub(r",\s*The$", "", s.strip())   # "Bahamas, The" -> "Bahamas"
    return s.strip() or None


def to_num(s):
    if pd.isna(s):
        return None
    s = re.sub(r"\[.*?\]", "", str(s))
    s = s.split("(")[0]
    m = re.search(r"[\d][\d,\.]*", s.replace(" ", ""))
    if not m:
        return None
    v = m.group(0).replace(",", "")
    try:
        f = float(v)
    except ValueError:
        return None
    return int(f) if f.is_integer() else f


def pick(tables, must):
    for t in tables:
        t = flat(t.copy())
        cols = " | ".join(t.columns).lower()
        if all(m in cols for m in must) and len(t) > 100:
            return t
    for i, t in enumerate(tables):
        print(i, list(flat(t.copy()).columns)[:8], len(t))
    raise SystemExit(f"no table with {must}")


def col(df, *keys):
    for c in df.columns:
        lc = c.lower()
        if all(k in lc for k in keys):
            return c
    raise KeyError(keys)


# ---------- Population
tabs, pop_url = get_tables("List_of_countries_and_dependencies_by_population")
t = pick(tabs, ["population", "date"])
c_country = next(c for c in t.columns if "location" in c.lower() or "country" in c.lower())
c_pop = next(c for c in t.columns if "population" in c.lower() and "%" not in c and "percent" not in c.lower())
c_date = col(t, "date")
pop = pd.DataFrame({
    "Country": t[c_country].map(clean_name),
    "Population": t[c_pop].map(to_num),
    "Date": t[c_date].astype(str).str.replace(r"\[.*?\]", "", regex=True).str.strip(),
})
pop = pop[pop.Country.notna() & ~pop.Country.str.lower().isin(["world"])].drop_duplicates("Country")

# ---------- Area
tabs, area_url = get_tables("List_of_countries_and_dependencies_by_area")
t = pick(tabs, ["total"])
c_country = next(c for c in t.columns if "country" in c.lower() or "dependency" in c.lower())
c_area = next(c for c in t.columns if "total" in c.lower() and "km" in c.lower())
area = pd.DataFrame({"Country": t[c_country].map(clean_name), "Area_km2": t[c_area].map(to_num)})
area = area[area.Country.notna() & ~area.Country.str.lower().isin(["world", "earth"])].drop_duplicates("Country")

# ---------- Info (continent + capital)
# "List of national capitals" lists every country with its continent and capital.
tabs, info_url = get_tables("List_of_national_capitals")
t = pick(tabs, ["city", "country", "continent"])
c_city, c_ctry, c_cont = col(t, "city"), col(t, "country"), col(t, "continent")
rows = {}
for _, rr in t.iterrows():
    n = clean_name(rr[c_ctry])
    raw_city = str(rr[c_city])
    if not n or "former" in raw_city.lower():
        continue
    city = clean_name(raw_city)
    cont = clean_name(rr[c_cont])
    if n not in rows:
        rows[n] = {"Country": n, "Continent": cont, "Capital": city}
    elif city and city not in rows[n]["Capital"]:
        rows[n]["Capital"] += "; " + city       # countries with several capitals
info = pd.DataFrame(rows.values())

# ---------- normalise names to the Info sheet (the canonical list)
ALIASES = {
    "Bahamas": "The Bahamas", "Gambia": "The Gambia",
    "Congo": "Republic of the Congo", "DR Congo": "Democratic Republic of the Congo",
    "Timor-Leste": "East Timor", "Czech Republic": "Czechia",
    "Côte d'Ivoire": "Ivory Coast", "Micronesia": "Federated States of Micronesia",
    "Federated States of Micronesia": "Federated States of Micronesia",
    "U.S. Virgin Islands": "United States Virgin Islands",
    "Saint Helena, Ascension and Tristan da Cunha": "Saint Helena",
}
canon = set(info.Country)


def norm(n):
    if n in canon:
        return n
    a = ALIASES.get(n)
    if a and a in canon:
        return a
    for c in canon:  # reverse alias
        if ALIASES.get(c) == n:
            return c
    return n


for df in (pop, area):
    df["Country"] = df["Country"].map(norm)

sources = pd.DataFrame([
    {"Sheet": "Population", "URL": pop_url, "Retrieved": TODAY},
    {"Sheet": "Area", "URL": area_url, "Retrieved": TODAY},
    {"Sheet": "Info", "URL": info_url, "Retrieved": TODAY},
])

# ---------- write named tables
wb = Workbook()
wb.remove(wb.active)
for name, tbl, df in [("Population", "tblPopulation", pop), ("Area", "tblArea", area),
                      ("Info", "tblInfo", info), ("Sources", "tblSources", sources)]:
    ws = wb.create_sheet(name)
    ws.append(list(df.columns))
    for rec in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in rec])
    ref = f"A1:{chr(64 + len(df.columns))}{len(df) + 1}"
    tab = Table(displayName=tbl, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)
    for i, c in enumerate(df.columns):
        ws.column_dimensions[chr(65 + i)].width = max(12, min(45, len(c) + 18))
wb.save("countries.xlsx")

for name, df in [("Population", pop), ("Area", area), ("Info", info), ("Sources", sources)]:
    print(f"{name}: {len(df)} rows")
miss = sorted(set(pop.Country) - canon)
print("Population names not in Info:", len(miss), miss[:40])
print("Saved countries.xlsx")
