#!/usr/bin/env python3
"""Tính đơn giá bình quân gia quyền cuối kỳ và giá trị xuất/tồn cuối.

CSV: ma_hang,ton_dau_sl,ton_dau_gt,nhap_sl,nhap_gt,xuat_sl
  don_gia = (ton_dau_gt + nhap_gt) / (ton_dau_sl + nhap_sl)
  gt_xuat = xuat_sl * don_gia ; ton_cuoi = ton_dau + nhap - xuat

  python3 gia_binh_quan.py du_lieu.csv [--out ket_qua.csv]
Cảnh báo: xuất vượt tồn, mẫu số = 0.
"""
import argparse, csv, re, sys


def so(s):
    s = str(s or "").strip().replace(" ", "")
    if not s or s == "-":
        return 0.0
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    elif re.fullmatch(r"-?\d{1,3}(,\d{3})+", s):
        s = s.replace(",", "")
    else:
        s = s.replace(",", ".")
    return float(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--out")
    a = ap.parse_args()
    cot = ["ma_hang", "ton_dau_sl", "ton_dau_gt", "nhap_sl", "nhap_gt", "xuat_sl"]
    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        thieu = [c for c in cot if c not in (r.fieldnames or [])]
        if thieu:
            sys.exit(f"Thiếu cột {thieu}; có {r.fieldnames}")
        rows = list(r)
    out, canh_bao = [], []
    for x in rows:
        sl = so(x["ton_dau_sl"]) + so(x["nhap_sl"])
        gt = so(x["ton_dau_gt"]) + so(x["nhap_gt"])
        xuat = so(x["xuat_sl"])
        if sl == 0:
            canh_bao.append(f"{x['ma_hang']}: tồn đầu + nhập = 0, không tính được đơn giá")
            out.append([x["ma_hang"], "", "", "", ""]); continue
        dg = gt / sl
        if xuat > sl:
            canh_bao.append(f"{x['ma_hang']}: xuất {xuat:g} > có thể xuất {sl:g}")
        out.append([x["ma_hang"], round(dg, 4), round(xuat * dg), sl - xuat, round(gt - xuat * dg)])
    head = ["ma_hang", "don_gia_bq", "gia_tri_xuat", "sl_ton_cuoi", "gt_ton_cuoi"]
    for o in out:
        print(" | ".join(str(v) for v in o))
    print("Tổng giá trị xuất:", sum(o[2] for o in out if o[2] != ""))
    for c in canh_bao:
        print("CẢNH BÁO:", c)
    if a.out:
        with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(head); w.writerows(out)
        print("Đã ghi", a.out)


main()
