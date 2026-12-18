#!/usr/bin/env python3
"""Đối chiếu tồn kho cuối ngày: sổ (MISA) với thực tế/kiểm kê (hoặc với bản chụp hôm trước + phát sinh).

Sổ (CSV):      ma_hang,ten_hang,so_luong,gia_tri
Thực tế (CSV): ma_hang,so_luong
Số 1.250.000 / 1,250,000 / 1250000 đều được. Không đoán: thiếu cột -> báo lỗi.

  python3 doi_ton_kho.py ton_misa.csv ton_thuc_te.csv [--dung-sai 0] [--out ket_qua.csv]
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


def doc(path, cot):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        thieu = [c for c in cot if c not in (r.fieldnames or [])]
        if thieu:
            sys.exit(f"{path}: thiếu cột {thieu}; có {r.fieldnames}")
        return list(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("so")
    ap.add_argument("thuc_te")
    ap.add_argument("--dung-sai", type=float, default=0.0, help="chênh số lượng được bỏ qua")
    ap.add_argument("--out")
    a = ap.parse_args()

    sổ = {}
    for r in doc(a.so, ["ma_hang", "so_luong", "gia_tri"]):
        k = r["ma_hang"].strip()
        d = sổ.setdefault(k, {"ten": r.get("ten_hang", ""), "sl": 0.0, "gt": 0.0})
        d["sl"] += so(r["so_luong"]); d["gt"] += so(r["gia_tri"])
    tt = {}
    for r in doc(a.thuc_te, ["ma_hang", "so_luong"]):
        k = r["ma_hang"].strip()
        tt[k] = tt.get(k, 0.0) + so(r["so_luong"])

    kq, am = [], []
    for k in sorted(set(sổ) | set(tt)):
        d = sổ.get(k)
        sl_so = d["sl"] if d else None
        sl_tt = tt.get(k)
        dg = (d["gt"] / d["sl"]) if d and d["sl"] else 0.0
        if d is None:
            tinh_trang, lech = "CHƯA CÓ TRONG SỔ", sl_tt
        elif sl_tt is None:
            tinh_trang, lech = "KHÔNG THẤY TRONG KIỂM KÊ", -sl_so
        else:
            lech = sl_tt - sl_so
            tinh_trang = "KHỚP" if abs(lech) <= a.dung_sai else ("THỪA" if lech > 0 else "THIẾU")
        if d and (d["sl"] < 0 or d["gt"] < 0):
            am.append(k)
        kq.append([k, d["ten"] if d else "", sl_so, sl_tt, lech, round(dg, 2), round(lech * dg, 0) if d else "", tinh_trang])

    head = ["ma_hang", "ten_hang", "sl_so", "sl_thuc_te", "chenh_lech", "don_gia_so", "gia_tri_chenh", "tinh_trang"]
    khong_khop = [r for r in kq if r[-1] != "KHỚP"]
    print(f"Tổng {len(kq)} mã | khớp {len(kq) - len(khong_khop)} | cần xem {len(khong_khop)}")
    for r in khong_khop:
        print(" | ".join(str(x) for x in r))
    if am:
        print("CẢNH BÁO tồn âm trong sổ:", ", ".join(am))
    if a.out:
        with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f); w.writerow(head); w.writerows(kq)
        print("Đã ghi", a.out)


main()
