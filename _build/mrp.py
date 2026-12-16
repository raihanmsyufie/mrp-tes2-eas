"""Mesin MRP untuk panduan Tes 2 dan EAS MRP.
Menghitung catatan MRP per barang sekaligus jejak langkah sel demi sel untuk engine web."""
import math

BARIS = ["GR", "SR", "OH", "NR", "POR", "POL"]
LABEL = {
    "GR": "Kebutuhan bruto",
    "SR": "Penerimaan terjadwal",
    "OH": "Persediaan di tangan",
    "NR": "Kebutuhan neto",
    "POR": "Penerimaan pesanan terencana",
    "POL": "Pengiriman pesanan terencana",
}
LABEL_BRUTO = {"GR": "Tanggal dibutuhkan", "POL": "Tanggal pengiriman pesanan"}


def rb(x):
    """angka gaya Indonesia, ribuan titik, desimal koma"""
    if x is None:
        return ""
    if abs(x - round(x)) < 1e-9:
        s = f"{int(round(x)):,}".replace(",", ".")
    else:
        s = f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".").rstrip("0").rstrip(",")
    return s.replace("-", "−")


def lot_teks(lot):
    if lot[0] == "lfl":
        return "LFL"
    if lot[0] == "eoq":
        return f"EOQ {rb(lot[1])}"
    if lot[0] == "poq":
        return f"POQ tiap {rb(lot[1])} minggu"
    return f"kelipatan {rb(lot[1])}"


def terapkan_lot(nr, lot):
    if lot[0] == "lfl":
        return nr
    q = lot[1]
    return math.ceil(nr / q - 1e-9) * q


def level(items, akar):
    lv = {k: 0 for k in akar}
    ubah = True
    while ubah:
        ubah = False
        for k, it in items.items():
            for a, _ in it.get("anak", []):
                if k in lv and lv.get(a, -1) < lv[k] + 1:
                    lv[a] = lv[k] + 1
                    ubah = True
    return lv


def induk_dari(items):
    ind = {k: [] for k in items}
    for k, it in items.items():
        for a, q in it.get("anak", []):
            ind[a].append((k, q))
    return ind


def hitung(P, bruto=False):
    """P: dict(minggu, items, jpi). items: kode -> dict(nama, lt, lot, oh, sr{t:q}, ss, anak[(kode,q)]).
    bruto=True: abaikan persediaan, penerimaan terjadwal, ukuran lot (rencana kebutuhan bruto)."""
    N = P["minggu"]
    items = P["items"]
    akar = list(P["jpi"].keys())
    lv = level(items, akar)
    urut = sorted(items.keys(), key=lambda k: (lv[k], list(items).index(k)))
    ind = induk_dari(items)
    H = {}
    langkah = []
    pd_ada = False

    def sel(k, r, t):
        return f"{k}-{r}-{t}"

    for k in urut:
        it = items[k]
        lt = it["lt"]
        lot = ("lfl",) if bruto else it.get("lot", ("lfl",))
        oh0 = 0 if bruto else it.get("oh", 0)
        sr = {} if bruto else it.get("sr", {})
        ss = 0 if bruto else it.get("ss", 0)
        GR = [0] * (N + 1); SR = [0] * (N + 1); OH = [0] * (N + 1); NR = [0] * (N + 1); POR = [0] * (N + 1)
        POL = {}
        OH[0] = oh0
        src_gr = {t: [] for t in range(N + 1)}
        ket_gr = {t: [] for t in range(N + 1)}
        for t in range(1, N + 1):
            if k in P["jpi"] and P["jpi"][k].get(t):
                GR[t] += P["jpi"][k][t]
                ket_gr[t].append(f"{rb(P['jpi'][k][t])}, langsung dari soal (kebutuhan {it['nama'].lower()} minggu {t})")
            for (p, q) in ind[k]:
                v = H[p]["POL"].get(t, 0)
                if v:
                    GR[t] += q * v
                    src_gr[t].append(sel(p, "POL", t))
                    ket_gr[t].append(f"{rb(q)} × pengiriman pesanan {items[p]['nama'].lower()} minggu {t} ({rb(v)}) = {rb(q*v)}")
        poq_cakup = {}
        for t in range(1, N + 1):
            SR[t] = sr.get(t, 0)
            avail = OH[t - 1] + SR[t]
            need = GR[t] + ss - avail
            if need > 0:
                NR[t] = need
                if lot[0] == "poq":
                    ikut = list(range(t + 1, min(N, t + lot[1] - 1) + 1))
                    POR[t] = need + sum(GR[u] for u in ikut)
                    poq_cakup[t] = ikut
                else:
                    POR[t] = terapkan_lot(need, lot)
            OH[t] = avail + POR[t] - GR[t]
            if POR[t]:
                tl = t - lt
                if tl < 1:
                    pd_ada = True
                    tl = 0
                POL[tl] = POL.get(tl, 0) + POR[t]
        H[k] = dict(GR=GR, SR=SR, OH=OH, NR=NR, POR=POR, POL=POL, lv=lv[k])

        # ---------- jejak langkah ----------
        nama = it["nama"]
        info = f"level {lv[k]}, waktu tunggu {lt} minggu"
        if not bruto:
            info += f", ukuran lot {lot_teks(lot)}, persediaan awal {rb(oh0)}"
            if ss:
                info += f", persediaan pengaman {rb(ss)}"
            if sr:
                info += ", penerimaan terjadwal " + ", ".join(f"{rb(v)} di minggu {t}" for t, v in sr.items())
        isi0 = {}
        if not bruto:
            isi0[sel(k, "OH", 0)] = rb(oh0)
            for t, v in sr.items():
                isi0[sel(k, "SR", t)] = rb(v)
        langkah.append(dict(barang=k, judul=f"Mulai {nama}", isi=isi0, src=[],
                            ket=f"<b>{nama}</b> ({info}). " + (
                                "Data yang langsung disalin dari soal ditulis dulu, yaitu persediaan awal di kolom Awal"
                                + (" dan penerimaan terjadwal di mingguannya." if sr else ".") if not bruto else
                                "Rencana bruto mengabaikan persediaan, jadi yang ditulis cuma kapan barang dibutuhkan dan kapan pesanannya dilepas.")))
        sepi = []

        def tutup_sepi():
            if not sepi or bruto:
                sepi.clear(); return
            isi = {sel(k, "OH", t): rb(OH[t]) for t in sepi}
            a, b = sepi[0], sepi[-1]
            rentang = f"minggu {a}" if a == b else f"minggu {a} sampai {b}"
            langkah.append(dict(barang=k, judul=f"{nama}, {rentang}", isi=isi, src=[],
                                ket=f"Di {rentang} tidak ada kebutuhan dan tidak ada barang masuk, jadi persediaan di tangan tetap {rb(OH[a])}."))
            sepi.clear()

        for t in range(1, N + 1):
            aktif = GR[t] or SR[t] or POR[t]
            if not aktif:
                sepi.append(t)
                continue
            tutup_sepi()
            if GR[t]:
                kt = "; ".join(ket_gr[t])
                if len(ket_gr[t]) > 1:
                    kt += f". Dijumlah jadi {rb(GR[t])}"
                langkah.append(dict(barang=k, judul=f"{nama}, kebutuhan bruto minggu {t}", isi={sel(k, "GR", t): rb(GR[t])}, src=src_gr[t],
                                    ket=f"Kebutuhan bruto minggu {t} = {kt}." + (
                                        " Kebutuhan komponen selalu diambil dari baris <b>pengiriman pesanan induk</b> karena komponen harus ada saat induk mulai dikerjakan." if src_gr[t] else "")))
            if bruto:
                if POR[t]:
                    tl = t - lt
                    langkah.append(dict(barang=k, judul=f"{nama}, pesan minggu {max(tl,0)}", isi={sel(k, "POL", max(tl, 0)): rb(POR[t])}, src=[sel(k, "GR", t)],
                                        ket=f"Dibutuhkan minggu {t}, waktu tunggu {lt} minggu, jadi pesanan dilepas minggu {t} − {lt} = <b>{tl}</b>." + (" Minggu ini sudah lewat dari awal rencana, jadi pesanannya <b>terlambat</b>." if tl < 1 else "")))
                continue
            if SR[t] and not GR[t]:
                langkah.append(dict(barang=k, judul=f"{nama}, barang masuk minggu {t}", isi={sel(k, "OH", t): rb(OH[t])}, src=[sel(k, "SR", t), sel(k, "OH", t - 1)],
                                    ket=f"Minggu {t} tidak ada kebutuhan, tetapi penerimaan terjadwal {rb(SR[t])} tiba. Persediaan = {rb(OH[t-1])} + {rb(SR[t])} = <b>{rb(OH[t])}</b>."))
                continue
            avail = OH[t - 1] + SR[t]
            ada = f"{rb(OH[t-1])}" + (f" + {rb(SR[t])} (penerimaan terjadwal)" if SR[t] else "")
            if NR[t]:
                ssk = f" + persediaan pengaman {rb(ss)}" if ss else ""
                langkah.append(dict(barang=k, judul=f"{nama}, kebutuhan neto minggu {t}", isi={sel(k, "NR", t): rb(NR[t])},
                                    src=[sel(k, "OH", t - 1)] + ([sel(k, "SR", t)] if SR[t] else []) + [sel(k, "GR", t)],
                                    ket=(f"Yang tersedia di minggu {t} = persediaan akhir minggu {t-1} {ada} = {rb(avail)}. " if SR[t] else f"Yang tersedia di minggu {t} hanya persediaan akhir minggu {t-1}, yaitu {rb(avail)}. ") +
                                        f"Kebutuhan neto = {rb(GR[t])}{ssk} − {rb(avail)} = <b>{rb(NR[t])}</b>."))
                if lot[0] == "lfl":
                    kl = f"Ukuran lot LFL, jadi yang diterima tepat sebesar kebutuhan neto, <b>{rb(POR[t])}</b>."
                elif lot[0] == "poq":
                    ik = poq_cakup[t]
                    rinci = " + ".join([rb(NR[t])] + [rb(GR[u]) for u in ik])
                    rentang = f"minggu {t}" + (f" sampai {ik[-1]}" if ik else "")
                    kl = (f"Ukuran lot POQ, satu pesanan menutup {rb(lot[1])} minggu sekaligus, yaitu {rentang}. "
                          f"Yang diterima = kebutuhan neto minggu ini + kebutuhan bruto minggu berikutnya dalam jendela = {rinci} = <b>{rb(POR[t])}</b>.")
                elif lot[0] == "eoq":
                    q = lot[1]
                    kl = (f"Ukuran lot EOQ = {rb(q)}. Setiap kali kurang, yang dipesan satu lot EOQ penuh, bukan sebesar kekurangannya. "
                          + (f"Kekurangan {rb(NR[t])} ≤ {rb(q)}, jadi yang diterima <b>{rb(POR[t])}</b>" if NR[t] <= q else f"Kekurangan {rb(NR[t])} > {rb(q)}, jadi diterima {rb(POR[t]//q)} lot = <b>{rb(POR[t])}</b>")
                          + f" dan sisa {rb(POR[t]-NR[t])} masuk persediaan untuk minggu-minggu berikutnya.")
                else:
                    kl = (f"Ukuran lot kelipatan {rb(lot[1])}. Kelipatan terkecil yang menutup {rb(NR[t])} adalah <b>{rb(POR[t])}</b>"
                          f" ({rb(POR[t]//lot[1])} × {rb(lot[1])}), sisanya {rb(POR[t]-NR[t])} masuk persediaan.")
                langkah.append(dict(barang=k, judul=f"{nama}, penerimaan minggu {t}", isi={sel(k, "POR", t): rb(POR[t])}, src=[sel(k, "NR", t)], ket=kl))
                tl = t - lt
                langkah.append(dict(barang=k, judul=f"{nama}, pesanan dilepas", isi={sel(k, "POL", max(tl, 0)): rb(H[k]['POL'][max(tl, 0)])}, src=[sel(k, "POR", t)],
                                    ket=f"Supaya diterima minggu {t} dengan waktu tunggu {lt} minggu, pesanan dilepas minggu {t} − {lt} = <b>{tl}</b>." + (
                                        " Minggu itu sebelum minggu 1, jadi pesanan ini <b>terlambat</b> (past due) dan harus ditulis di jawaban." if tl < 1 else "")))
                langkah.append(dict(barang=k, judul=f"{nama}, persediaan minggu {t}", isi={sel(k, "OH", t): rb(OH[t])}, src=[sel(k, "POR", t), sel(k, "GR", t)],
                                    ket=f"Persediaan akhir minggu {t} = {rb(avail)} + {rb(POR[t])} − {rb(GR[t])} = <b>{rb(OH[t])}</b>." + (
                                        f" Sisa ini sama dengan persediaan pengaman, sesuai tujuannya." if ss and OH[t] == ss else "")))
            else:
                langkah.append(dict(barang=k, judul=f"{nama}, cukup dari persediaan minggu {t}", isi={sel(k, "OH", t): rb(OH[t])},
                                    src=[sel(k, "OH", t - 1)] + ([sel(k, "SR", t)] if SR[t] else []) + [sel(k, "GR", t)],
                                    ket=(f"Yang tersedia {ada} = {rb(avail)}, cukup" if SR[t] else f"Persediaan akhir minggu {t-1} sebesar {rb(avail)} cukup")+f" untuk kebutuhan {rb(GR[t])}" + (f" sambil menjaga pengaman {rb(ss)}" if ss else "") +
                                        f". Tidak perlu pesan. Persediaan = {rb(avail)} − {rb(GR[t])} = <b>{rb(OH[t])}</b>."))
        tutup_sepi()

    return dict(H=H, urut=urut, lv=lv, langkah=langkah, pd=pd_ada)


def blok_mrp(P, judul="", bruto=False, barang=None, cat="", id_=None):
    """Bangun blok engine 'mrp'. barang: subset barang yang ditampilkan (default semua)."""
    R = hitung(P, bruto)
    N = P["minggu"]
    tampil = barang or R["urut"]
    baris = ["GR", "POL"] if bruto else BARIS
    lab = LABEL_BRUTO if bruto else LABEL
    data = []
    for k in tampil:
        it = P["items"][k]
        h = R["H"][k]
        data.append(dict(kode=k, nama=it["nama"],
                         info=f"LT {it['lt']}" + ("" if bruto else f" · {lot_teks(it.get('lot', ('lfl',)))}" + (f" · SS {rb(it['ss'])}" if it.get('ss') else "")),
                         lv=h["lv"]))
    langkah = [l for l in R["langkah"] if l["barang"] in tampil]
    # sel sumber yang tidak ditampilkan dibuang
    ada = set()
    for k in tampil:
        for r in baris:
            for t in range(0, N + 1):
                ada.add(f"{k}-{r}-{t}")
    for l in langkah:
        l["src"] = [s for s in l["src"] if s in ada]
        l["isi"] = {a: v for a, v in l["isi"].items() if a in ada}
    langkah = [l for l in langkah if l["isi"]]
    return dict(t="mrp", id=id_ or ("m" + str(abs(hash(judul + str(tampil))) % 10**6)), judul=judul, minggu=N,
                pd=R["pd"], awal=not bruto, baris=[[r, lab[r]] for r in baris], barang=data, langkah=langkah, cat=cat)


def dana(P, R, biaya, mode="pesan", minggu_per_bulan=None):
    """biaya: kode -> dict(harga, pesan (per pesanan), simpan (per unit per minggu)).
    mode 'pesan': harga dibayar di minggu pesanan dilepas. 'terima': di minggu diterima."""
    N = P["minggu"]
    out = {}
    for k, b in biaya.items():
        h = R["H"][k]
        baris = {}
        for t in range(0, N + 1):
            pol = h["POL"].get(t, 0)
            por = h["POR"][t] if t >= 1 else 0
            beli = (pol if mode == "pesan" else por) * b.get("harga", 0)
            pesan = b.get("pesan", 0) if pol else 0
            pesan_unit = b.get("pesan_unit", 0) * pol
            rakit = b.get("rakit", 0) * (pol if mode == "pesan" else por)
            simpan = b.get("simpan", 0) * (h["OH"][t] if t >= 1 else 0)
            tot = beli + pesan + pesan_unit + rakit + simpan
            if abs(tot) > 1e-9 or (t == 0 and pol):
                baris[t] = dict(beli=beli, pesan=pesan + pesan_unit, rakit=rakit, simpan=simpan, total=tot)
        out[k] = baris
    return out


DLABEL = {"OH": "Persediaan di tangan", "POR": "Penerimaan pesanan terencana", "POL": "Pengiriman pesanan terencana",
          "HB": "Harga × pesanan", "BP": "Biaya pesan", "BS": "Biaya simpan", "BR": "Biaya perakitan", "DN": "Dana minggu ini"}


def blok_dana(P, biaya, mode="pesan", judul="", id_=None, cat="", satuan="$", lot_mode=False):
    """Mesin dana: baris OH, POR, POL dibawa dari catatan MRP (terisi sejak awal), baris biaya diisi sel demi sel.
    biaya: kode -> dict(harga, pesan (per pesanan), pesan_unit, simpan (per unit per minggu), rakit (per unit))"""
    R = hitung(P)
    N = P["minggu"]
    kode = list(biaya.keys())
    isi0 = {}
    data = []
    langkah = []
    pd = False
    tot = {t: 0 for t in range(0, N + 1)}
    src_tot = {t: [] for t in range(0, N + 1)}
    for k in kode:
        h = R["H"][k]; b = biaya[k]; it = P["items"][k]
        rows = ["OH", "POR", "POL"]
        if b.get("harga"): rows.append("HB")
        if b.get("pesan") or b.get("pesan_unit"): rows.append("BP")
        if b.get("simpan"): rows.append("BS")
        if b.get("rakit"): rows.append("BR")
        rows.append("DN")
        info = []
        if b.get("harga"): info.append(f"harga {satuan}{rb(b['harga'])}")
        if b.get("pesan"): info.append(f"pesan {satuan}{rb(b['pesan'])}/pesanan")
        if b.get("pesan_unit"): info.append(f"pesan {satuan}{rb(b['pesan_unit'])}/unit")
        if b.get("simpan"): info.append(f"simpan {satuan}{rb(b['simpan'])}/unit/minggu")
        if b.get("rakit"): info.append(f"rakit {satuan}{rb(b['rakit'])}/unit")
        data.append(dict(kode=k, nama=it["nama"], info=", ".join(info), lv=h["lv"], baris=rows))
        isi0[f"{k}-OH-0"] = rb(h["OH"][0])
        for t in range(1, N + 1):
            isi0[f"{k}-OH-{t}"] = rb(h["OH"][t])
            if h["POR"][t]: isi0[f"{k}-POR-{t}"] = rb(h["POR"][t])
        for t, v in h["POL"].items():
            isi0[f"{k}-POL-{t}"] = rb(v)
            if t == 0: pd = True
        langkah.append(dict(barang=k, judul=f"Mulai {it['nama']}", isi={}, src=[f"{k}-POL-{t}" for t in h["POL"]],
                            ket=f"<b>{it['nama']}</b>. Baris persediaan, penerimaan, dan pengiriman pesanan sudah terisi dari catatan MRP (sel hijau muda). "
                                f"Biayanya {', '.join(info)}. " + ("" if not b.get("harga") else "Harga dibayar di minggu pesanan <b>dilepas</b>." if mode == "pesan" else "Harga dibayar di minggu barang <b>diterima</b>.")))
        for t in range(0, N + 1):
            pol = h["POL"].get(t, 0)
            por = h["POR"][t] if t >= 1 else 0
            oh = h["OH"][t] if t >= 1 else 0
            q_bayar = pol if mode == "pesan" else por
            sel_bayar = f"{k}-POL-{t}" if mode == "pesan" else f"{k}-POR-{t}"
            dn = 0; srcdn = []
            mg = "minggu " + str(t) if t else "sebelum minggu 1"
            if b.get("harga") and q_bayar:
                v = b["harga"] * q_bayar; dn += v
                langkah.append(dict(barang=k, judul=f"{it['nama']}, harga {mg}", isi={f"{k}-HB-{t}": rb(v)}, src=[sel_bayar],
                                    ket=f"{'Pesanan dilepas' if mode=='pesan' else 'Barang diterima'} {rb(q_bayar)} unit di {mg}. Harga = {satuan}{rb(b['harga'])} × {rb(q_bayar)} = <b>{satuan}{rb(v)}</b>."))
                srcdn.append(f"{k}-HB-{t}")
            if (b.get("pesan") or b.get("pesan_unit")) and pol:
                if b.get("pesan"):
                    v = b["pesan"]; kt = f"Ada satu pesanan dilepas di {mg}, jadi biaya pesan dibayar sekali = <b>{satuan}{rb(v)}</b>, berapa pun jumlah unitnya."
                else:
                    v = b["pesan_unit"] * pol; kt = f"Biaya pesan per unit, jadi {satuan}{rb(b['pesan_unit'])} × {rb(pol)} = <b>{satuan}{rb(v)}</b>."
                dn += v
                langkah.append(dict(barang=k, judul=f"{it['nama']}, biaya pesan {mg}", isi={f"{k}-BP-{t}": rb(v)}, src=[f"{k}-POL-{t}"], ket=kt))
                srcdn.append(f"{k}-BP-{t}")
            if b.get("simpan") and oh:
                v = b["simpan"] * oh; dn += v
                langkah.append(dict(barang=k, judul=f"{it['nama']}, biaya simpan {mg}", isi={f"{k}-BS-{t}": rb(round(v, 4))}, src=[f"{k}-OH-{t}"],
                                    ket=f"Persediaan akhir {mg} = {rb(oh)} unit. Biaya simpan = {satuan}{rb(b['simpan'])} × {rb(oh)} = <b>{satuan}{rb(round(v,4))}</b>."))
                srcdn.append(f"{k}-BS-{t}")
            if b.get("rakit") and q_bayar:
                v = b["rakit"] * q_bayar; dn += v
                langkah.append(dict(barang=k, judul=f"{it['nama']}, biaya perakitan {mg}", isi={f"{k}-BR-{t}": rb(v)}, src=[sel_bayar],
                                    ket=f"Barang dirakit sendiri, biaya perakitan = {satuan}{rb(b['rakit'])} × {rb(q_bayar)} = <b>{satuan}{rb(v)}</b>."))
                srcdn.append(f"{k}-BR-{t}")
            if dn:
                if len(srcdn) > 1:
                    kt = f"Jumlah {it['nama'].lower()} {mg} = jumlah biaya di kolom ini = <b>{satuan}{rb(round(dn,4))}</b>."
                else:
                    kt = f"Hanya ada satu biaya di kolom ini, jadi jumlah {mg} = <b>{satuan}{rb(round(dn,4))}</b>."
                langkah.append(dict(barang=k, judul=f"{it['nama']}, dana {mg}", isi={f"{k}-DN-{t}": rb(round(dn, 4))}, src=srcdn, ket=kt))
                tot[t] += dn; src_tot[t].append(f"{k}-DN-{t}")
    if len(kode) > 1:
        data.append(dict(kode="Σ", nama="Semua barang", info="jumlah dana per minggu", lv="–", baris=["DN"]))
        for t in range(0, N + 1):
            if tot[t]:
                langkah.append(dict(barang="Σ", judul=f"Total dana minggu {t}", isi={f"Σ-DN-{t}": rb(round(tot[t], 4))}, src=src_tot[t],
                                    ket=f"Dana yang disediakan minggu {t} = jumlah dana semua barang di kolom ini = <b>{satuan}{rb(round(tot[t],4))}</b>."))
    semua = sorted({r for d in data for r in d["baris"]}, key=list(DLABEL).index)
    return dict(t="mrp", id=id_ or "dana", judul=judul, minggu=N, pd=pd, awal=True, baris=[[r, DLABEL[r]] for r in semua],
                barang=data, langkah=langkah, isi0=isi0, cat=cat, total=round(sum(tot.values()), 4))
