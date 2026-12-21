"""Ubah hasil scrape halaman BMKG (JSON Firecrawl berisi 'markdown') menjadi data/bmkg_patikarya.json.
Usage: python3 social/update_bmkg.py <scrape.json>"""
import sys, json, re, datetime as dt, pathlib
BLN = {"Jan":1,"Feb":2,"Mar":3,"Apr":4,"Mei":5,"Jun":6,"Jul":7,"Agu":8,"Agt":8,"Sep":9,"Okt":10,"Nov":11,"Des":12}
def tgl(s):
    d, m, y = re.search(r"(\d{1,2}) (\w{3}) (\d{4})", s).groups(); return dt.date(int(y), BLN[m], int(d))
md = json.load(open(sys.argv[1]))["markdown"]; L = md.split("\n")
cells = lambda l: [x.strip() for x in l.strip().strip("|").split("|")]
big = [cells(l) for l in L if l.startswith("|") and l.count("|") > 50 and "---" not in l]
hrs = next(r for r in big if re.fullmatch(r"\d\d\.\d\d", r[0]))
cond = next(r for r in big if r[0][0].isalpha() and not r[0].startswith(("Barat", "Timur", "Utara", "Selatan", "Tenggara", "Barat")))
temp = next(r for r in big if r[0].endswith("°"))
rh = next(r for r in big if r[0].endswith("%"))
wind = next(r for r in big if "km/j" in r[0])
nowline = next(l for l in L if l.startswith("Saat ini Pemutakhiran"))
upd = next(l for l in L if l.startswith("## Prakiraan per Jam")).split("Pemutakhiran:")[1].strip().replace("•", "")
i0 = L.index(nowline)
vals = [l.strip() for l in L[i0+1:i0+14] if l.strip()]
now = {"tanggal": tgl(nowline).isoformat(), "jam": re.search(r"(\d\d\.\d\d) WITA", nowline).group(1),
       "t": int(vals[0].split()[0]), "c": vals[1],
       "rh": int(re.search(r"(\d+)%", md).group(1)),
       "w": float(re.search(r"Kecepatan Angin: ([\d,]+)", md).group(1).replace(",", ".")),
       "dir": re.search(r"Arah Angin dari: (.+)", md).group(1).strip()}
out = {}; prev = None
day = tgl(L[L.index(next(l for l in L if l.startswith("## Prakiraan per Jam")))+2])
for i, h in enumerate(hrs):
    hh = int(h[:2])
    if prev is not None and hh < prev: day += dt.timedelta(1)
    prev = hh
    out.setdefault(day.isoformat(), {})[hh] = dict(c=cond[i], t=int(temp[i].strip("°")), rh=int(rh[i].strip("%")), w=float(wind[i].split()[0].replace(",", ".")))
p = pathlib.Path(__file__).parent / "data/bmkg_patikarya.json"
json.dump({"sumber": "BMKG prakiraan cuaca 73.01.05.2002 Patikarya", "update": " ".join(upd.split()), "now": now, "days": out}, open(p, "w"), ensure_ascii=False)
print(now); print("update:", upd)
for k, v in out.items(): print(k, len(v), [v[h]["c"] for h in sorted(v)][:24])
