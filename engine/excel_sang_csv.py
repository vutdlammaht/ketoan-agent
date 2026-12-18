#!/usr/bin/env python3
"""Đọc file Excel .xlsx (MISA SME xuất ra) và in/ghi CSV — chỉ dùng thư viện chuẩn của Python.

  python3 excel_sang_csv.py file.xlsx                 # liệt kê sheet + 15 dòng đầu mỗi sheet
  python3 excel_sang_csv.py file.xlsx --sheet 1 --out ra.csv [--bo-dong 5]

--bo-dong N: bỏ N dòng đầu (tiêu đề công ty, tên báo cáo của MISA) để dòng tiêu đề cột lên đầu.
File .xls (Excel đời cũ) không đọc được: mở bằng Excel/Numbers rồi Lưu thành .xlsx.
"""
import argparse, csv, re, sys, zipfile
import xml.etree.ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def cot_so(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def doc_xlsx(path):
    if not zipfile.is_zipfile(path):
        sys.exit(f"{path}: không phải .xlsx (có thể là .xls đời cũ) — mở bằng Excel rồi Lưu thành .xlsx")
    z = zipfile.ZipFile(path)
    chung = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            chung.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    sheets = []
    for s in wb.find("m:sheets", NS):
        t = rels[s.get(REL)].lstrip("/")
        t = t if t.startswith("xl/") else "xl/" + t
        rows = []
        for row in ET.fromstring(z.read(t)).iter(f"{{{NS['m']}}}row"):
            vals = {}
            for c in row.findall("m:c", NS):
                v = c.find("m:v", NS)
                typ = c.get("t")
                if typ == "s" and v is not None:
                    val = chung[int(v.text)]
                elif typ == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(f"{{{NS['m']}}}t"))
                else:
                    val = v.text if v is not None else ""
                vals[cot_so(c.get("r"))] = val
            if vals:
                r = [""] * (max(vals) + 1)
                for i, val in vals.items():
                    r[i] = val
                rows.append(r)
        sheets.append((s.get("name"), rows))
    return sheets


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xlsx")
    ap.add_argument("--sheet", type=int, help="số thứ tự sheet, bắt đầu từ 1")
    ap.add_argument("--bo-dong", type=int, default=0)
    ap.add_argument("--out")
    a = ap.parse_args()
    sheets = doc_xlsx(a.xlsx)
    if not a.sheet:
        for i, (ten, rows) in enumerate(sheets, 1):
            print(f"== Sheet {i}: {ten} ({len(rows)} dòng)")
            for j, r in enumerate(rows[:15], 1):
                print(f"{j:>3}: " + " | ".join(r))
        return
    ten, rows = sheets[a.sheet - 1]
    rows = rows[a.bo_dong:]
    if a.out:
        with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(rows)
        print(f"Đã ghi {a.out}: {len(rows)} dòng từ sheet '{ten}'")
    else:
        csv.writer(sys.stdout).writerows(rows)


main()
