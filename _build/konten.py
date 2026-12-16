"""Merakit konten v3: babak inti mengikuti tiga materi (MRP, pengadaan, KPI), isi lama ditempel dan diberi tanda."""
import json, importlib, sys, re, copy
sys.path.insert(0, "/home/claude/web/_build")
from k_umum import *
import k_mrp, k_adaan, k_log, k_kin, k_bonus, k_kamus, k_mrp3, k_adaan3, k_kpi3

# ---------- kumpulkan semua langkah ----------
S = {}
for m in (k_mrp, k_adaan, k_log, k_kin, k_bonus, k_kamus):
    b = m.babak()
    for bb in (b if isinstance(b, list) else [b]):
        for l in bb["langkah"]:
            S[l["id"]] = l
for m in (k_mrp3, k_adaan3, k_kpi3):
    S.update(m.langkah())


def ambil(id_, p):
    l = copy.deepcopy(S[id_])
    l["p"] = p
    return l


BABAK = [
    ("1", "Babak 1 · MRP", [
        ("n-mrp-peta", "P"), ("n-awesome1", "P"), ("n-awesome2", "P"), ("n-awesome3", "P"), ("n-gabung", "P"), ("m-ss", "P"),
        ("n-lot1", "P"), ("n-lot2", "P"), ("n-lot3", "P"), ("n-lot4", "P"), ("n-mrp2", "P"),
        ("m-kenapa", "O"), ("m-struktur", "O"), ("m-jumlah", "O"), ("m-bruto", "O"), ("m-baris", "O"), ("m-dana", "P"),
        ("n-kapasitas", "P"), ("n-erp", "P"), ("m-erp", "O"),
        ("n-sp1", "P"), ("n-sp2", "P"), ("n-sp3", "P"), ("n-sp4", "P"),
        ("b-coffee", "P"), ("b-z25", "P"), ("b-audio", "P"), ("b-z21", "P"), ("b-meubel", "P"),
        ("m-jati12", "O"), ("m-jati3", "O"), ("m-jati4", "O"), ("m-jati5", "O"), ("m-kertas", "P")]),
    ("2", "Babak 2 · Pengadaan dan pemasok", [
        ("n-beli-peta", "P"), ("p-strategis", "O"), ("p-tugas", "O"), ("n-beli-alur", "P"), ("p-rutin", "O"), ("p-tender", "O"),
        ("n-sourcing", "P"), ("n-mob", "P"), ("n-metode", "P"), ("n-tco", "P"), ("p-kriteria", "O"),
        ("p-ahp1", "P"), ("p-ahp2", "P"), ("p-ahp3", "P"), ("n-srm", "P"), ("n-scorecard", "P"), ("n-sd", "P"), ("p-kinerja", "O"),
        ("b-metallo", "P"), ("b-uraian25", "O"), ("b-uraian24", "O")]),
    ("3", "Babak 3 · KPI rantai pasok", [
        ("n-kin", "P"), ("n-kpi", "P"), ("n-poa", "P"), ("n-scor", "P"), ("n-bsc", "P"),
        ("k-kenapa", "O"), ("k-metode", "O"), ("k-langkah", "O"),
        ("k-contoh", "P"), ("k-gudang", "P"), ("k-pesanan", "P"), ("k-bench", "P"), ("k-lean", "O"), ("k-dpmo", "O")]),
    ("L", "Lampiran · Logistik", [("l-konsep", "O"), ("l-simpan", "O"), ("l-distribusi", "O"), ("l-esai", "O")]),
]

META_BARU = {"b-coffee": "Soal lama", "b-z25": "Soal lama", "b-audio": "Soal lama", "b-z21": "Soal lama", "b-meubel": "Soal lama",
             "b-metallo": "Soal lama", "b-uraian25": "Soal lama", "b-uraian24": "Soal lama"}


def babak_inti():
    out = []
    for no, jd, ids in BABAK:
        out.append(dict(judul=jd, nomor=no, langkah=[ambil(i, p) for i, p in ids]))
    return out


def halaman_peta(inti):
    n_all = sum(len(b["langkah"]) for b in inti)
    n_p = sum(1 for b in inti for l in b["langkah"] if l["p"] == "P")
    kol = [
        ("MRP", [("Garis besar MRP", "permintaan dependen, lima input", "n-mrp-peta", "P", None), ("Struktur dan ledakan", "kit Awesome", "n-awesome1", "P", None),
                 ("Rencana bruto", "mundur sebesar LT", "n-awesome2", "P", None), ("Rencana neto LFL", "level demi level", "n-awesome3", "P", None),
                 ("Ada pengaman atau lot?", "", "m-ss", "P", "tanya"), ("Lot sizing LFL, EOQ, POQ", "biaya setup lawan simpan", "n-lot1", "P", None),
                 ("MRP II dan dana", "tarif × jumlah", "n-mrp2", "P", None), ("Kapasitas dan ERP", "order splitting", "n-kapasitas", "P", None),
                 ("Latihan dan soal lama", "Alpha, sendi pinggul, coffee table", "n-sp1", "P", None)]),
        ("Pengadaan", [("Kenapa strategis", "profit leverage", "n-beli-peta", "P", None), ("Alur dan dokumen", "three-way matching", "n-beli-alur", "P", None),
                       ("Make atau buy?", "titik impas", "n-mob", "P", "tanya"), ("Pilih pemasok", "weighted point, TCO", "n-metode", "P", None),
                       ("AHP IndoMotor", "bobot berpasangan", "p-ahp1", "P", None), ("Hubungan dan kinerja", "SRM, scorecard", "n-srm", "P", None),
                       ("Supplier development, e-procurement", "", "n-sd", "P", None)]),
        ("KPI", [("Apa yang dinilai", "finansial lawan operasional", "n-kin", "P", None), ("Menyusun KPI", "lima tingkat, CSF", "n-kpi", "P", None),
                 ("POA", "tujuh dimensi aktivitas", "n-poa", "P", None), ("SCOR", "Plan sampai Return", "n-scor", "P", None),
                 ("BSC dan SMART", "empat perspektif", "n-bsc", "P", None), ("Hitungan KPI", "ITO, OTD, benchmarking", "k-contoh", "P", None)]),
    ]
    blok = [
        cerita(f"Tes 2 dan EAS mengikuti tiga materi, yaitu MRP, pengadaan dan pemasok, serta KPI rantai pasok. Ceritanya satu perusahaan. {mark('MRP menghitung bahan apa yang dibutuhkan dan kapan, pengadaan memilih dari siapa bahan itu dibeli, dan KPI menilai apakah rantai pasoknya berjalan baik')}.",
               "Hitungan paling banyak memakan nilai, sedangkan teori jarang diuji panjang. Karena itu setiap topik teori diberi gambaran besar yang bisa diklik dan kartu <b>Kerangka jawaban</b>, yaitu urutan cerita untuk menjawab soal uraian lengkap dengan contoh paragraf jadi."),
        peta(kol, "Peta besar, klik kotak untuk lompat ke langkahnya",
             cat=f"Kotak bergaris putus adalah titik keputusan. Jalur prioritas berisi {n_p} dari {n_all} langkah. Nyalakan <b>Mode prioritas</b> di atas untuk menyembunyikan langkah dan blok Opsional."),
        tabel(["Ujian", "No 1", "No 2", "No 3", "No 4"], [
            ["Tes II 2025", "MRP coffee table, biaya penjepit", "Pemilihan supplier, kriteria Dickson", "Strategi distribusi FastFresh", "SCOR dan benchmarking 85% lawan 98%"],
            ["EAS 2025", "MRP produk Z, dana komponen U", "Skor berbobot MetalloTech", "Logistik internal dan eksternal FreshSnack", "ITO, OFR, lead time ElectroMart"],
            ["EAS 2024", "MRP COMPO dan DECK, dana per minggu", "Prosedur pengadaan dan e-procurement", "Penyimpanan dan distribusi susu", "Akar masalah dan Lean"],
            ["EAS 2021", "MRP produk Z, dana U V W", "–", "–", "Tujuan, SCOR, benchmark OEM"],
        ], judul="Pola soal yang pernah keluar", kiri=[1, 2, 3, 4]),
        kartu("Cara pakai halaman ini", ul([
            "Setiap langkah bertanda <span class='chip chip-P'>Prioritas</span> atau <span class='chip chip-O'>Opsional</span>. Prioritas wajib tamat, Opsional untuk dibaca kalau ada waktu.",
            "Di dalam halaman, blok tertentu juga diberi tanda. Saklar <b>Mode prioritas</b> menyembunyikan semua yang Opsional, termasuk dari menu dan tombol Lanjut.",
            "Setiap soal ditulis utuh di kartu <b>Soal</b>. Butir yang sedang dikerjakan distabilo.",
            "Tabel MRP dan tabel hitungan lain bisa diisi sel demi sel lewat tombol <b>Maju</b> dan <b>Mundur</b>. Sel baru kuning, sel sumber berbingkai hijau.",
            "Kotak visual teori bisa diklik untuk membuka penjelasannya. Kartu biru <b>Kerangka jawaban</b> berisi urutan cerita dan contoh paragraf jadi.",
            "<a href='#cs-mrp'>Cheat sheet</a> mengumpulkan blok bertanda Krusial dan Opsional dengan tampilan yang sama seperti di perjalanan.",
            "Tombol Tandai selesai menyimpan progres di browser ini."])),
        kartu("Konvensi yang dipakai", ul([
            "Persediaan di tangan di tabel MRP dicatat sebagai persediaan akhir minggu, dan biaya simpan dikenakan pada persediaan akhir minggu.",
            "EOQ memesan satu lot penuh setiap kali kurang. Kalau kekurangan lebih besar dari satu lot, dipesan beberapa lot.",
            "Q* dibulatkan ke bilangan bulat terdekat, interval POQ juga.",
            "Ukuran lot berupa angka kelipatan dibulatkan ke atas.",
            "Dana MRP dibayar di minggu pesanan dilepas, kecuali soal menyebut lain."]), "catat"),
    ]
    return dict(judul="Mulai di sini", nomor="", langkah=[L("peta", "Tes 2 dan EAS MRP, dari struktur produk sampai rapor rantai pasok", "MRP · pengadaan dan pemasok · KPI rantai pasok",
        f"<p>{mark('Mulai dari jalur prioritas, baru buka yang opsional kalau waktunya cukup')}. Peta di bawah menunjukkan urutan belajarnya.</p>", blok)])


def cheat(inti):
    lg = []
    for no, kode, jd in (("1", "cs-mrp", "Cheat sheet MRP"), ("2", "cs-adaan", "Cheat sheet pengadaan"), ("3", "cs-kpi", "Cheat sheet KPI")):
        b = next(x for x in inti if x["nomor"] == no)
        blok = []
        for l in b["langkah"]:
            ambil_ = [copy.deepcopy(x) for x in l["blok"] if x.get("cs")]
            if not ambil_:
                continue
            blok.append(teks(f'<h2>{l["judul"]}</h2><p style="text-align:center"><a href="#{l["id"]}">Buka langkahnya</a></p>'))
            for x in ambil_:
                x.pop("pr", None)
                if x.get("t") in ("tahap", "mrp", "ahp"):
                    x["id"] = x.get("id", "x") + "-cs"
                blok.append(x)
        lg.append(L(kode, jd, "Salinan blok bertanda Krusial dan Opsional",
                    f"<p>Isi halaman ini sama persis dengan blok di perjalanan. {mark('Pilih sendiri kartu yang masuk kertas catatan, mulai dari yang Krusial')}.</p>", blok))
    return dict(judul="Cheat sheet", nomor="", langkah=lg)


def kilat():
    blok = [
        buka([
            ("Soal MRP (nilai 40–50)", ul(["Gambar pohon struktur produk, tulis level dan kode level terendah.",
                                          "Ledakkan jumlah dari atas ke bawah kalau diminta, barang dengan dua induk dijumlah.",
                                          "Buat kerangka catatan MRP untuk semua barang, isi level demi level. Kebutuhan komponen = unit per induk × pengiriman pesanan induk di minggu yang sama.",
                                          "Neto = bruto + pengaman − persediaan akhir minggu lalu − penerimaan terjadwal. Pesanan dilepas = minggu diterima − waktu tunggu, kalau ≤ 0 tulis terlambat.",
                                          "Kalau ada lot sizing, hitung tiap teknik lalu tabel biaya setup ditambah simpan. Kalau ada dana, harga × pesanan + biaya pesan + biaya simpan per minggu."])),
            ("Soal pengadaan (nilai 25)", ul(["Kalau angka skor berbobot, kalikan bobot × skor lalu jumlah, pemenang nilai tertinggi.",
                                             "Kalau AHP, jumlah kolom, normalisasi, bobot rata-rata baris, bobot global, nilai pemasok.",
                                             "Kalau make or buy, titik impas = biaya tetap ÷ selisih biaya variabel.",
                                             "Kalau uraian, pakai kartu Kerangka jawaban (prosedur, sourcing, SRM, e-procurement) dan tutup dengan keputusan tegas."])),
            ("Soal KPI (nilai 25)", ul(["Tulis rumus KPI, substitusi, hasil, bandingkan dengan target atau benchmark.",
                                       "Tafsirkan selisihnya dalam poin persentase dan dampak finansialnya.",
                                       "Kalau uraian, petakan ke SCOR (Plan, Source, Make, Deliver, Return) atau BSC (empat perspektif), lalu cek SMART."])),
            ("Teori kalau keluar", ul(["Buka dengan definisi satu kalimat.", "Beri dua sampai tiga poin isi dari visual teori.", "Kaitkan ke kasus di soal.", "Tutup dengan rekomendasi atau kesimpulan tegas."])),
        ], terbuka=False),
        tabel(["Angka", "Dari mana", "Nilai"], [
            ["Kit Awesome, D bruto lawan neto", "ledakan lawan catatan MRP", "800 lawan 510"],
            ["Lot sizing komponen B", "setup + simpan", "LFL $700, EOQ $775, POQ $495"],
            ["Q* komponen B", "√(2 × 1.404 × 100 ÷ 52)", "73,48 ≈ 73, POQ 3 minggu"],
            ["Make or buy", "200 juta ÷ (25.000 − 15.000)", "20.000 unit"],
            ["Weighted point", "Σ bobot × skor", "A 80,25, B 81,50, C 79,50"],
            ["Scorecard supplier X", "36,8 + 39,6 + 19,4", "95,8, kategori A"],
            ["Profit leverage", "hemat 5% dari Rp600 juta", "laba 50 jadi 80, setara penjualan Rp1.600 juta"],
            ["Bobot AHP IndoMotor", "rata-rata baris", "0,163; 0,291; 0,422; 0,045; 0,079"],
        ], judul="Angka kunci untuk cek cepat", kiri=[1]),
        jebak([
            "Kebutuhan komponen diambil dari <b>pengiriman pesanan induk</b>, bukan dari kebutuhan bruto induk.",
            "Persediaan induk dipakai dulu sebelum menghitung komponen.",
            "EOQ memesan satu lot penuh, bukan sebesar kekurangan. Sisa persediaannya kena biaya simpan.",
            "Jendela POQ dimulai di minggu pertama yang kurang.",
            "D dan H di rumus EOQ harus satuan waktu yang sama.",
            "Pesanan yang jatuh di minggu 0 atau negatif ditulis terlambat.",
            "AHP dibagi jumlah <b>kolom</b>, bobot dari rata-rata <b>baris</b>.",
            "Three-way matching membayar jumlah yang benar diterima."], "Kesalahan paling sering"),
    ]
    return dict(judul="Jalur kilat", nomor="", langkah=[L("kilat", "Jalur kilat sebelum ujian", "Urutan minimal per nomor, angka kunci, kesalahan paling sering",
        f"<p>Halaman ini dibaca terakhir sebelum masuk ruang ujian. {mark('Klik tiap kotak untuk membuka urutan kerjanya')}.</p>", blok)])


def lampiran_kamus():
    l = ambil("kamus", "O")
    l["judul"] = "Kamus rumus versi lama"
    return dict(judul="Lampiran · Kamus rumus", nomor="", langkah=[l])


def koma_math(o):
    """koma desimal di dalam LaTeX diganti {,} supaya MathJax tidak membacanya sebagai pemisah"""
    if isinstance(o, str):
        return re.sub(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", lambda m: re.sub(r"(\d),(\d)", r"\1{,}\2", m.group(0)), o, flags=re.S)
    if isinstance(o, list):
        return [koma_math(x) for x in o]
    if isinstance(o, dict):
        return {k: (koma_math(v) if k not in ("tex",) else re.sub(r"(\d),(\d)", r"\1{,}\2", v)) for k, v in o.items()}
    return o


def kumpul():
    inti = babak_inti()
    babak = [halaman_peta(inti)] + inti + [cheat(inti), kilat(), lampiran_kamus()]
    return koma_math(dict(kode="mrp-tes2-eas", merek="Tes 2 dan EAS MRP", babak=babak))


if __name__ == "__main__":
    K = kumpul()
    s = "window.KONTEN = " + json.dumps(K, ensure_ascii=False) + ";\n"
    open("/home/claude/web/situs/konten.js", "w").write(s)
    n = sum(len(b["langkah"]) for b in K["babak"])
    print(len(s) // 1024, "KB,", n, "langkah")
