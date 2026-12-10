"""Semua angka panduan Tes 2 dan EAS MRP -> hasil.json"""
import json, math
import numpy as np
import mrp, soal

H = {}

# ---------------- CPMK5 ----------------
R = mrp.hitung(soal.MOTOR)
H["motor_dana_terima"] = mrp.dana(soal.MOTOR, R, soal.MOTOR_BIAYA_SLIDE, "terima")
H["motor_dana_pesan"] = mrp.dana(soal.MOTOR, R, soal.MOTOR_BIAYA_SLIDE, "pesan")

def lot_tabel(gr, oh0, lot):
    N = len(gr); OH = [oh0] + [0] * N; NR = [0] * (N + 1); POR = [0] * (N + 1); POL = [0] * (N + 1)
    for t in range(1, N + 1):
        need = gr[t - 1] - OH[t - 1]
        if need > 0:
            NR[t] = need
            POR[t] = need if lot == "lfl" else math.ceil(need / lot) * lot if False else (lot if need <= lot else math.ceil(need / lot) * lot)
        OH[t] = OH[t - 1] + POR[t] - gr[t - 1]
        if POR[t]:
            POL[t - 1] = POR[t]
    return dict(OH=OH, NR=NR, POR=POR, POL=POL)

g = soal.LOT_GR
dbar = sum(g) / len(g); D = dbar * 52; Hh = soal.LOT5["h"] * 52
eoq_raw = math.sqrt(2 * D * soal.LOT5["S"] / Hh); eoq = round(eoq_raw)
lfl = lot_tabel(g, 35, "lfl"); eq = lot_tabel(g, 35, eoq)
def tc(t):
    n = sum(1 for x in t["POR"] if x); s = sum(t["OH"][1:])
    return dict(pesan=n, simpan=s, total=n * soal.LOT5["S"] + s * soal.LOT5["h"])
H["lot"] = dict(dbar=dbar, D=D, H=Hh, eoq_raw=eoq_raw, eoq=eoq, lfl=lfl, eoq_t=eq, tc_lfl=tc(lfl), tc_eoq=tc(eq))

# ujian lama
for nm, b in [("Z25", soal.Z_BIAYA), ("Z21", soal.Z_BIAYA), ("AUDIO", soal.AUDIO_BIAYA), ("COFFEE", soal.COFFEE_BIAYA)]:
    P = getattr(soal, nm); Rr = mrp.hitung(P)
    H[nm + "_dana"] = mrp.dana(P, Rr, b, "pesan")
Pm = soal.MEUBEL; Rm = mrp.hitung(Pm)
H["MEUBEL_dana"] = mrp.dana(Pm, Rm, {"KY": dict(harga=5)}, "pesan")

# ---------------- CPMK6 AHP ----------------
def ahp(A):
    A = np.array(A, float); col = A.sum(0); N = A / col; w = N.mean(1)
    lam = float((A @ w / w).mean()); n = len(A); ci = (lam - n) / (n - 1) if n > 2 else 0
    RI = {1: 0, 2: 0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32}[n]
    return dict(A=A.tolist(), col=col.tolist(), N=N.tolist(), w=w.tolist(), lam=lam, ci=ci, cr=(ci / RI if RI else 0))

K = [[1, 1/3, 1/3, 5, 3], [3, 1, 1/3, 7, 5], [3, 3, 1, 5, 5], [1/5, 1/7, 1/5, 1, 1/3], [1/3, 1/5, 1/5, 3, 1]]
H["ahp_kriteria"] = ahp(K)
H["ahp_kirim"] = ahp([[1, 2, 5], [1/2, 1, 3], [1/5, 1/3, 1]])
H["ahp_tekno"] = ahp([[1, 5, 7], [1/5, 1, 3], [1/7, 1/3, 1]])
sub = [  # kriteria, sub, bobot global slide, nilai S1 S2 S3
    ("Inovasi", "Teknologi", .082, [.723, .193, .083]), ("Inovasi", "Tim R&D", .082, [.143, .429, .429]),
    ("Waktu kirim", "Jarak", .175, [.275, .657, .068]), ("Waktu kirim", "Kapasitas", .074, [.260, .633, .106]),
    ("Waktu kirim", "Histori", .042, [.275, .657, .068]), ("Kualitas", "Sertifikasi", .265, [.639, .087, .274]),
    ("Kualitas", "Praktik kualitas", .104, [.432, .237, .250]), ("Kualitas", "Kesan pelanggan", .053, [.430, .330, .240]),
    ("Komunikasi", "Infrastruktur", .027, [.193, .083, .723]), ("Komunikasi", "Manajer", .018, [.320, .280, .400]),
    ("Finansial", "Penawaran", .040, [.193, .083, .723]), ("Finansial", "Potensi", .040, [.320, .280, .400])]
agg = [sum(s[2] * s[3][i] for s in sub) for i in range(3)]
H["ahp_sub"] = sub; H["ahp_agg"] = agg
# EAS 2025 B2 MetalloTech
mw = dict(w=[.4, .3, .2, .1], A=[9, 8, 7, 9], B=[8, 9, 9, 7], C=[7, 7, 8, 8])
H["metallo"] = {s: sum(a * b for a, b in zip(mw["w"], mw[s])) for s in "ABC"}

# ---------------- CPMK8 ----------------
H["slideA"] = dict(ito=1_500_000 / 500_000, ofr=1080 / 1200, lt_gap=5 - 3)
H["bench_slide"] = dict(lt=10000 * 3 * .01 * 50, ofr=10000 * .08 * 5, cpo=10000 * 4)
H["bench_slide"]["total"] = sum(H["bench_slide"].values())
# Latihan 1 Lean
seb = [2, 3, 5, 4, 10, 12]; ses = [2 - 1 + 0, 2, 4, 3, 4, 10]; ses[0] = 1
lt_s, lt_d = sum(seb), sum(ses)
H["lean"] = dict(seb=seb, ses=ses, lt_s=lt_s, lt_d=lt_d, turun=(lt_s - lt_d) / lt_s, selisih=[a - b for a, b in zip(seb, ses)])
# Latihan 2 gudang
def gud(hpp, aw, ak, so, hari=90):
    avg = (aw + ak) / 2; ito = hpp / avg; doi = hari / ito
    return dict(avg=avg, ito=ito, doi=doi, sor=so / hari)
H["gudang"] = dict(sby=gud(900, 250, 350, 3), mlg=gud(1200, 400, 600, 9))
# Latihan 3 OTD POR
tot = 2500; tepat = 2250 + 75 + 50; sempurna = 2250
H["prima"] = dict(otd=tepat / tot, por=sempurna / tot, gap_otd=.97 - tepat / tot, gap_por=.95 - sempurna / tot,
                  tambah_otd=math.ceil(.97 * tot - tepat), tambah_por=math.ceil(.95 * tot - sempurna))
# Latihan 4 DPMO
sb = [45, 30, 25, 20, 80]; sd = [20, 15, 10, 5, 30]
dpmo = lambda d: d / (10000 * 5) * 1e6
H["dpmo"] = dict(sb=sb, sd=sd, ds=sum(sb), dd=sum(sd), dpmo_s=dpmo(sum(sb)), dpmo_d=dpmo(sum(sd)),
                 turun=(dpmo(sum(sb)) - dpmo(sum(sd))) / dpmo(sum(sb)), red=[a - b for a, b in zip(sb, sd)])
# Latihan 5 Transindo
n = 20000
lt_loss = (7 - 4) * .005 * n * 400_000
komp = (.96 - .88) * n * 25_000
ops = (45_000 - 32_000) * n
H["trans"] = dict(gap_lt=3, gap_ofr=.08, gap_cpo=13_000, hilang_pesanan=(7 - 4) * .005 * n, lt_loss=lt_loss,
                  telat=(.96 - .88) * n, komp=komp, ops=ops, total=lt_loss + komp + ops)
# EAS 2025 B4 ElectroMart
H["electro"] = dict(ito=2.4e9 / 6e8, ofr=1700 / 2000, lt_gap=6 - 4, lt_pct=(6 - 4) / 4)
# EAS 2021 B3 OEM vs benchmark (ukuran kinerja Heizer dan Render)
def heiz(cogs, inv, aset, jual):
    return dict(inv=inv, pct_aset=inv / aset, ito=cogs / inv, wos=inv / (cogs / 52))
H["oem"] = dict(oem=heiz(720_000, 45_000, 350_000, 1_000_000), ben=heiz(935_000, 55_000, 600_000, 1_200_000))

json.dump(H, open("hasil.json", "w"), indent=1, default=float)
if __name__ == "__main__":
    print(json.dumps({k: H[k] for k in ["lot", "ahp_agg", "metallo", "lean", "gudang", "prima", "dpmo", "trans", "electro", "oem", "bench_slide"]}, indent=0, default=float)[:4000])
    print("AHP w", [round(x, 3) for x in H["ahp_kriteria"]["w"]], "col", [round(x, 2) for x in H["ahp_kriteria"]["col"]], "CR", round(H["ahp_kriteria"]["cr"], 3))
    print("kirim", [round(x, 3) for x in H["ahp_kirim"]["w"]], "tekno", [round(x, 3) for x in H["ahp_tekno"]["w"]])
    for nm in ["Z25", "Z21", "AUDIO", "COFFEE", "MEUBEL"]:
        print(nm, {k: {t: v["total"] for t, v in b.items()} for k, b in H[nm + "_dana"].items()})
