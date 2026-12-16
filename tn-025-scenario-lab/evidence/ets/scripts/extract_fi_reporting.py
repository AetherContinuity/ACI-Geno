"""Extract Table3 from supplied original ZIP. Requires openpyxl."""
import sys, zipfile, io, csv
from openpyxl import load_workbook
with zipfile.ZipFile(sys.argv[1]) as z:
    w = load_workbook(io.BytesIO(z.read("FI-Reporting data.xlsx")), data_only=True)
rows = list(w["Table3"].values)
keys = ["TypeOfuse","NameProjectOrProgramme","1000Euros","StatusAndYearDisbursed"]
indices = [rows[0].index(k) for k in keys]
data = [[row[i] for i in indices] for row in rows[1:] if row[indices[2]] not in (None,"")]
assert len(data)==7
assert sum(int(row[2]) for row in data)==592175
writer=csv.writer(sys.stdout,lineterminator="\n")
writer.writerow(keys)
writer.writerows(data)
