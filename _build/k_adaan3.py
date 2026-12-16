"""Babak pengadaan versi materi baru."""
from k_umum import *


def sel(r, c):
    return f"{r},{c}"


def rp_j(x):
    return "Rp" + rb(x) + " juta"


def langkah():
    out = {}

    # ===== 1. peta pengadaan dan profit leverage =====
    pl_rows = [["Penjualan", "1.000", ""], ["Biaya pembelian", "600", ""], ["Biaya lain", "350", ""], ["Laba", "50", ""]]
    pl_lk = [dict(judul="Penjualan", isi={"0,2": "1.000"}, src=["0,1"], ket="Penjualan tidak berubah, tetap Rp1.000 juta."),
             dict(judul="Hemat 5%", isi={"1,2": "600 × 0,95 = <b>570</b>"}, src=["1,1"], ket="Biaya pembelian turun 5%, yaitu hemat Rp30 juta."),
             dict(judul="Biaya lain", isi={"2,2": "350"}, src=["2,1"], ket="Biaya lain tetap."),
             dict(judul="Laba baru", isi={"3,2": "1.000 − 570 − 350 = <b>80</b>"}, src=["0,2", "1,2", "2,2"],
                  ket="Laba naik dari 50 menjadi 80, yaitu naik <b>60%</b>. Seluruh penghematan Rp30 juta langsung menjadi laba."),
             dict(judul="Pembanding", isi={}, src=["3,2"],
                  ket="Kalau laba Rp80 juta dikejar lewat penjualan dengan margin 5%, penjualan harus menjadi 80 ÷ 5% = <b>Rp1.600 juta</b>, naik 60%. Hemat 5% di pembelian setara dengan menaikkan penjualan 60%.")]
    out["n-beli-peta"] = L("n-beli-peta", "Garis besar pengadaan dan efek leverage laba", "Tugas procurement, apa yang dibeli, kenapa strategis",
        f"<p>Ford pernah menyebut bagian pembelian sebagai pengendali laba perusahaan. Alasannya ada di angka. {mark('50–70% biaya produk manufaktur berasal dari pembelian bahan dan komponen')}, jadi penghematan kecil di pembelian langsung terasa di laba.</p>",
        [
            cerita("Tugas procurement adalah menyediakan input berupa barang dan jasa yang dibutuhkan produksi maupun kegiatan lain di perusahaan. Tugas ini berubah dari administrasi pembelian menjadi kegiatan strategis karena porsi biayanya sangat besar."),
            cs(ubin([("Bahan baku", "raw materials", "<p>Bahan yang diolah menjadi produk, misalnya baja lembaran untuk rangka motor.</p>"),
                     ("Barang modal", "capital equipment", "<p>Mesin dan peralatan jangka panjang.</p>"),
                     ("MRO", "maintenance, repair, operating", "<p>Suku cadang mesin, alat tulis kantor, dan kebutuhan operasional lain.</p>"),
                     ("Jasa transportasi", "pengiriman", "<p>Jasa angkut barang masuk dan keluar.</p>"),
                     ("Jasa konsultasi", "keahlian luar", "<p>Konsultan, auditor, dan jasa profesional lain.</p>")], "Apa saja yang disediakan procurement", "grid"), "O"),
            kartu_soal("Efek leverage laba", ["Sebuah perusahaan punya <b>penjualan Rp1.000 juta</b>, <b>biaya pembelian Rp600 juta</b>, <b>biaya lain Rp350 juta</b>, dan <b>laba Rp50 juta</b> (margin 5%)."],
                       ditanya=["Berapa laba kalau biaya pembelian berhasil dihemat 5%?", "Berapa penjualan yang dibutuhkan untuk mencapai laba yang sama lewat penjualan dengan margin 5%?"]),
            tahap("leverage", ["Komponen (Rp juta)", "Sebelum", "Sesudah hemat 5%"], pl_rows, pl_lk, judul="Profit leverage effect", sorot=[3]),
            kalk([("hemat", "Penghematan biaya pembelian", 0, 0.15, 0.01, 0.05, "pct", 0), ("beli", "Biaya pembelian (Rp juta)", 300, 800, 10, 600, "", 0)],
                 [("Laba baru (Rp juta)", "1000 - beli*(1-hemat) - (950-beli)", "", 0), ("Kenaikan laba", "(1000 - beli*(1-hemat) - (950-beli))/50 - 1", "pct", 0),
                  ("Penjualan setara, margin 5% (Rp juta)", "(1000 - beli*(1-hemat) - (950-beli))/0.05", "", 0)],
                 judul="Geser penghematan dan porsi pembelian",
                 cat="Biaya lain disesuaikan supaya laba awal tetap Rp50 juta. Makin besar porsi pembelian, makin kuat efek leverage-nya."),
            cs(rumus(r"\begin{aligned} \text{Laba baru} &= \text{Penjualan} - \text{Pembelian}(1 - h) - \text{Biaya lain} \\ \text{Penjualan setara} &= \dfrac{\text{Laba baru}}{\text{margin}} \end{aligned}",
                     "Dipakai untuk soal profit leverage", [("h", r"\text{persentase penghematan pembelian}")]), "K"),
            cs(kerangka("Mengapa pengadaan bersifat strategis", [
                "Porsi biaya. 50–70% biaya produk berasal dari pembelian.",
                "Efek leverage. Hemat 5% di pembelian bisa menaikkan laba 60%, setara menaikkan penjualan 60%.",
                "Dampak ke kualitas dan waktu. Pemasok menentukan kualitas bahan dan ketepatan pasokan.",
                "Penutup. Karena itu keputusan pengadaan melibatkan produksi, teknik, keuangan, dan pemasaran, selain bagian pembelian."],
                "Pengadaan bersifat strategis karena 50–70% biaya produk manufaktur berasal dari pembelian bahan dan komponen. Penghematan kecil langsung menjadi laba. Pada perusahaan dengan penjualan Rp1.000 juta, pembelian Rp600 juta, dan laba Rp50 juta, hemat 5% pembelian menaikkan laba menjadi Rp80 juta atau naik 60%. Kenaikan laba yang sama lewat penjualan dengan margin 5% butuh penjualan Rp1.600 juta. Selain biaya, pemasok juga menentukan kualitas dan ketepatan waktu bahan sehingga keputusan pengadaan perlu melibatkan banyak fungsi."), "K"),
            latihan([("Penjualan Rp2.000 juta, pembelian Rp1.200 juta, biaya lain Rp700 juta. Berapa laba baru (Rp juta) kalau pembelian dihemat 10%?", 220, 0.5,
                      "Laba awal 2.000 − 1.200 − 700 = 100. Pembelian menjadi 1.080. Laba baru 2.000 − 1.080 − 700 = 220.", "Rp juta")]),
        ], p="P")

    # ===== 2. alur dan dokumen =====
    out["n-beli-alur"] = L("n-beli-alur", "Alur pengadaan dan enam dokumennya", "PR sampai invoice, dan three-way matching",
        f"<p>Setiap pembelian meninggalkan jejak dokumen. {mark('PO, bukti penerimaan, dan invoice dicocokkan sebelum pembayaran')}, inilah three-way matching.</p>",
        [
            cs(ubin([("PR", "purchase requisition", "<p>Permintaan pembelian dari bagian pengguna (user) ke bagian pembelian.</p>"),
                     ("RFQ / RFP", "request for quotation / proposal", "<p>Permintaan penawaran harga atau proposal ke calon pemasok.</p>"),
                     ("PO", "purchase order", "<p>Pesanan resmi yang mengikat pembeli dan pemasok.</p>"),
                     ("Surat jalan", "delivery note", "<p>Dokumen yang menyertai barang saat dikirim.</p>"),
                     ("GRN / BPB", "goods receipt note", "<p>Bukti barang telah diterima dan diperiksa gudang.</p>"),
                     ("Invoice", "faktur tagihan", "<p>Tagihan dari pemasok sebagai dasar pembayaran.</p>")],
                    "Urutan dokumen pengadaan, klik tiap kotak", "rantai", bawah="Three-way matching. PO, GRN, dan invoice dicocokkan jumlah dan harganya sebelum dibayar."), "K"),
            cs(kerangka("Prosedur pengadaan", [
                "Buka dengan pemicu, yaitu kebutuhan dari bagian pengguna yang dituangkan di PR.",
                "Lanjutkan pencarian pemasok lewat RFQ atau RFP, evaluasi penawaran, lalu terbitkan PO.",
                "Barang datang dengan surat jalan, diperiksa gudang, dan dicatat di GRN.",
                "Tutup dengan pembayaran setelah three-way matching (PO, GRN, invoice) cocok, lalu sebut manfaatnya, yaitu mencegah pembayaran barang yang tidak dipesan atau tidak diterima."],
                "Pengadaan dimulai saat bagian pengguna mengajukan purchase requisition. Bagian pembelian lalu mengirim request for quotation atau request for proposal ke beberapa calon pemasok, mengevaluasi penawarannya, dan menerbitkan purchase order kepada pemasok terpilih. Barang dikirim bersama surat jalan, diperiksa gudang, dan dicatat dalam goods receipt note. Pembayaran dilakukan setelah purchase order, goods receipt note, dan invoice dicocokkan (three-way matching) sehingga perusahaan hanya membayar barang yang benar dipesan dan benar diterima."), "K"),
            latihan([("PO 1.000 unit, GRN mencatat 950 unit diterima, invoice menagih 1.000 unit dengan harga $4. Berapa tagihan ($) yang seharusnya dibayar?", 3800, 0.5,
                      "Three-way matching memakai jumlah yang benar diterima, 950 × $4 = $3.800. Selisih 50 unit dikembalikan ke pemasok.", "$")]),
        ], p="P")

    # ===== 3. dimensi dan sourcing =====
    out["n-sourcing"] = L("n-sourcing", "Dimensi pengadaan, single atau multiple sourcing", "Pergeseran cara membeli",
        f"<p>Cara membeli bergeser dari mengejar harga termurah ke mencari nilai terbaik. {mark('Setiap dimensi pengadaan punya versi lama dan versi baru')}.</p>",
        [
            cs(tabel(["Dimensi", "Pendekatan lama", "Pendekatan baru"], [
                ["Harga", "Harga terendah", "Nilai terbaik untuk uang (best value for money)"],
                ["Kuantitas", "Beli banyak sekaligus, stok tinggi", "Sering dan dalam jumlah kecil"],
                ["Spesifikasi", "Standardisasi", "Kustomisasi"],
                ["Waktu", "Menekan pemasok", "Penjadwalan bersama dan berbagi informasi"],
                ["Kualitas", "Diperiksa pembeli", "Dikendalikan pemasok"],
                ["Sumber", "Banyak pemasok", "Single sourcing, kemitraan, segmentasi pemasok"]], judul="Dimensi pengadaan", kiri=[1, 2]), "K"),
            cs(tabel(["", "Single sourcing", "Multiple sourcing"], [
                ["Kelebihan", "Hubungan erat dan kolaboratif, harga lebih baik karena volume besar, kualitas lebih konsisten", "Risiko pasokan tersebar, persaingan harga antarpemasok, kapasitas lebih fleksibel"],
                ["Kekurangan", "Risiko gangguan pasokan tinggi, bergantung pada satu pemasok", "Biaya administrasi dan koordinasi lebih besar, kualitas bisa berbeda antarpemasok"]],
                judul="Single lawan multiple sourcing", kiri=[1, 2]), "K"),
            kartu("Jalan tengah", "<p class='j'><b>Dual sourcing</b>, yaitu dua pemasok untuk satu barang. Risikonya lebih kecil daripada single sourcing, tetapi hubungannya tetap erat.</p>"),
            cs(kerangka("Memilih single, multiple, atau dual sourcing", [
                "Identifikasi sifat barang di kasus (strategis atau rutin, risiko pasokan tinggi atau rendah).",
                "Barang strategis dengan pemasok andal cenderung single sourcing untuk kemitraan dan kualitas konsisten.",
                "Barang rutin atau risiko pasokan tinggi cenderung multiple sourcing.",
                "Tutup dengan rekomendasi, misalnya dual sourcing kalau kasus butuh keduanya."]), "O"),
        ], p="P")

    # ===== 4. make or buy =====
    vol = [10000, 20000, 30000]
    mrows = [[f"{rb(v)} unit", "", "", ""] for v in vol]
    mlk = []
    for i, v in enumerate(vol):
        mk = 200 + 0.015 * v; by = 0.025 * v
        mlk.append(dict(judul=f"{rb(v)} unit", isi={sel(i, 1): f"200 + 0,015 × {rb(v)} = <b>{rb(mk)}</b>", sel(i, 2): f"0,025 × {rb(v)} = <b>{rb(by)}</b>",
                                                    sel(i, 3): "<b>" + ("Buy" if by < mk else "Make" if mk < by else "Sama (titik impas)") + "</b>"}, src=[],
                        ket=f"Make = biaya tetap Rp200 juta + Rp15.000 × {rb(v)}. Buy = Rp25.000 × {rb(v)}. Dalam juta rupiah, Make {rb(mk)} dan Buy {rb(by)}."))
    out["n-mob"] = L("n-mob", "Make or buy dan titik impasnya", "Contoh komponen dengan biaya tetap Rp200 juta",
        f"<p>Membuat sendiri butuh biaya tetap, membeli tidak. {mark('Di bawah titik impas lebih murah membeli, di atasnya lebih murah membuat')}.</p>",
        [
            cs(tabel(["Make, produksi sendiri", "Buy, beli dari pemasok"], [
                ["Melindungi teknologi dan kompetensi inti", "Pemasok punya skala ekonomi dan keahlian khusus"],
                ["Kontrol kualitas dan jadwal lebih ketat", "Volume kecil, tidak sebanding dengan investasi"],
                ["Memanfaatkan kapasitas yang menganggur", "Perusahaan bisa fokus pada kompetensi inti"],
                ["Tidak ada pemasok yang andal atau memadai", "Lebih fleksibel terhadap perubahan teknologi dan permintaan"]], judul="Alasan make dan alasan buy", kiri=[0, 1]), "O"),
            kartu_soal("Komponen, make atau buy", ["Kalau dibuat sendiri, ada <b>biaya tetap Rp200 juta per tahun</b> dan <b>biaya variabel Rp15.000 per unit</b>. Kalau dibeli, harganya <b>Rp25.000 per unit</b>."],
                       ditanya=["Hitung titik impas (BEP) volume.", "Bandingkan biaya make dan buy pada volume 10.000, 20.000, dan 30.000 unit, lalu tentukan keputusannya."]),
            cs(rumus(r"\begin{aligned} FC + v_m Q &= v_b Q \\ Q^* &= \dfrac{FC}{v_b - v_m} \\ &= \dfrac{200.000.000}{25.000 - 15.000} \\ &= 20.000 \text{ unit} \end{aligned}",
                     "Dipakai untuk titik impas make or buy", [("FC", r"\text{biaya tetap kalau membuat sendiri}"), ("v_m", r"\text{biaya variabel per unit kalau membuat}"), ("v_b", r"\text{harga beli per unit}"), ("Q^*", r"\text{volume titik impas}")]), "K"),
            tahap("mob", ["Volume per tahun", "Make (Rp juta)", "Buy (Rp juta)", "Lebih murah"], mrows, mlk, judul="Butir 2. Biaya pada tiga volume"),
            kalk([("Q", "Volume per tahun (unit)", 0, 40000, 1000, 15000, "", 0), ("FC", "Biaya tetap make (Rp juta)", 50, 400, 10, 200, "", 0),
                  ("vm", "Biaya variabel make (Rp ribu/unit)", 5, 24, 1, 15, "", 0), ("vb", "Harga beli (Rp ribu/unit)", 16, 40, 1, 25, "", 0)],
                 [("Biaya make (Rp juta)", "FC + vm*Q/1000", "", 1), ("Biaya buy (Rp juta)", "vb*Q/1000", "", 1), ("Titik impas (unit)", "FC*1000/(vb-vm)", "", 0)],
                 judul="Geser volume dan biaya", grafik=dict(x="Q", xmin=0, xmax=40000, xl="Volume per tahun (unit)", yl="Rp juta",
                                                              garis=[dict(l="Make", f="FC + vm*Q/1000"), dict(l="Buy", f="vb*Q/1000")])),
            cs(catat("<p class='j'>Titik impas 20.000 unit. Kalau kebutuhan di bawah 20.000 unit, <b>beli</b>. Kalau di atas 20.000 unit, <b>buat sendiri</b>. Selain biaya, pertimbangkan kualitas, risiko pasokan, dan kompetensi inti.</p>"), "K"),
            latihan([("Biaya tetap Rp150 juta, biaya variabel make Rp20.000, harga beli Rp30.000. Berapa titik impasnya (unit)?", 15000, 0.5, "150.000.000 ÷ (30.000 − 20.000) = 15.000 unit.", "unit")]),
        ], p="P")

    # ===== 5. metode pemilihan dan weighted point =====
    w = [0.35, 0.30, 0.20, 0.15]
    krit = ["Kualitas", "Harga", "Ketepatan pengiriman", "Layanan"]
    sk = {"A": [80, 90, 70, 75], "B": [90, 70, 85, 80], "C": [70, 85, 80, 90]}
    tot = {s: sum(a * b for a, b in zip(w, v)) for s, v in sk.items()}
    wrows = [[k, rb(w[i]), "", "", ""] for i, k in enumerate(krit)] + [["Nilai terboboti", "1", "", "", ""]]
    w0 = {sel(i, 1 + j + 1): str(sk[s][i]) for i in range(4) for j, s in enumerate("ABC")}
    wlk = []
    for j, s in enumerate("ABC"):
        for i in range(4):
            wlk.append(dict(judul=f"Supplier {s}, {krit[i].lower()}", isi={sel(i, 2 + j): f"{rb(w[i])} × {sk[s][i]} = <b>{rb(round(w[i]*sk[s][i], 2))}</b>"}, src=[sel(i, 1)],
                            ket=f"Bobot {krit[i].lower()} {rb(w[i])} dikali skor supplier {s} {sk[s][i]}."))
        wlk.append(dict(judul=f"Total supplier {s}", isi={sel(4, 2 + j): f"<b>{rb(round(tot[s], 2))}</b>"}, src=[sel(i, 2 + j) for i in range(4)],
                        ket=f"Nilai terboboti supplier {s} = jumlah keempat hasil kali = <b>{rb(round(tot[s], 2))}</b>."))
    out["n-metode"] = L("n-metode", "Metode pemilihan pemasok dan weighted point", "Contoh tiga supplier, empat kriteria",
        f"<p>Ada empat cara memilih pemasok, dan yang paling banyak dipakai adalah weighted point. {mark('Nilai terboboti = Σ (bobot × skor)')}, pemasok dengan nilai tertinggi menang walaupun harganya bukan yang termurah.</p>",
        [
            cs(ubin([("Categorical", "baik, netral, buruk", "<p>Penilaian kualitatif tiap kriteria. Sederhana, tetapi subjektif.</p>"),
                     ("Weighted point", "bobot × skor", "<p>Skor tiap kriteria dikalikan bobot kepentingannya lalu dijumlah. Paling banyak dipakai.</p>"),
                     ("AHP", "perbandingan berpasangan", "<p>Bobot diperoleh dari perbandingan berpasangan. Cocok untuk kriteria dan subkriteria bertingkat. Dibahas penuh di kasus PT IndoMotor.</p>"),
                     ("TCO", "biaya total", "<p>Membandingkan seluruh biaya selama siklus hidup barang, termasuk harga beli.</p>")],
                    "Empat metode pemilihan pemasok", "grid", awal=1, atas="Pemilihan pemasok adalah kegiatan strategis. Kriterianya harus mencerminkan strategi rantai pasok, umumnya kualitas, harga, dan ketepatan pengiriman."), "K"),
            kartu_soal("Tiga supplier, empat kriteria", ["Perusahaan menilai tiga calon supplier dengan skala 1–100. Total bobot kriteria = 1."],
                       tabel=[("Data penilaian", ["Kriteria", "Bobot", "Supplier A", "Supplier B", "Supplier C"],
                               [[k, rb(w[i])] + [sk[s][i] for s in "ABC"] for i, k in enumerate(krit)])],
                       ditanya=["Hitung nilai terboboti setiap supplier.", "Supplier mana yang dipilih?"]),
            tahap("wp", ["Kriteria", "Bobot", "Supplier A", "Supplier B", "Supplier C"], wrows, wlk, isi0=w0, judul="Nilai terboboti", sorot=[4],
                  awal="Sel hijau muda berisi skor dari soal. Tekan <b>Maju</b> untuk mengubahnya menjadi bobot × skor."),
            cs(rumus(r"N_j = \sum_{i} w_i \, s_{ij}, \qquad \sum_i w_i = 1", "Dipakai untuk weighted point", [("N_j", r"\text{nilai terboboti pemasok } j"), ("w_i", r"\text{bobot kriteria } i"), ("s_{ij}", r"\text{skor pemasok } j \text{ di kriteria } i")]), "K"),
            catat(f"<p class='j'>Supplier B terpilih dengan nilai tertinggi {rb(tot['B'])}, walaupun harganya bukan yang termurah. Supplier A {rb(tot['A'])} dan supplier C {rb(tot['C'])}.</p>"),
            latihan([("Kalau bobot kualitas dan harga ditukar (harga 0,35, kualitas 0,30), berapa nilai supplier A?", 0.30 * 80 + 0.35 * 90 + 0.2 * 70 + 0.15 * 75, 0.01,
                      "0,30 × 80 + 0,35 × 90 + 0,20 × 70 + 0,15 × 75 = 80,75.", "")]),
        ], p="P")

    # ===== 6. TCO =====
    out["n-tco"] = L("n-tco", "Total cost of ownership", "Harga beli bukan biaya total",
        f"<p>Harga beli hanya puncak gunung es. {mark('TCO = harga beli + semua biaya tersembunyi untuk memperoleh, menggunakan, dan membuang barang')}.</p>",
        [
            cs(ubin([("Harga beli", "yang terlihat", "<p>Bagian yang muncul di penawaran dan sering jadi satu-satunya pembanding.</p>"),
                     ("Administrasi dan pemesanan", "", "<p>Biaya membuat PO, negosiasi, dan mengurus dokumen.</p>"),
                     ("Transportasi dan asuransi", "", "<p>Ongkos angkut dan premi asuransi barang.</p>"),
                     ("Inspeksi dan barang cacat", "", "<p>Biaya memeriksa barang datang dan menangani barang cacat.</p>"),
                     ("Penyimpanan", "", "<p>Biaya menyimpan persediaan.</p>"),
                     ("Perawatan dan suku cadang", "", "<p>Biaya selama barang dipakai.</p>"),
                     ("Downtime", "karena terlambat", "<p>Produksi berhenti karena barang terlambat datang.</p>")], "Komponen TCO, harga beli di atas, biaya tersembunyi di bawah", "grid"), "K"),
            kartu("Contoh pola", "<p class='j'>Pemasok yang harganya 5% lebih murah tetapi sering mengirim barang cacat dan terlambat bisa membuat biaya total justru naik karena biaya inspeksi, pengerjaan ulang, dan downtime lebih besar daripada selisih harganya.</p>"),
            latihan([("Pemasok P menawarkan $100 per unit dengan biaya cacat dan keterlambatan $3 per unit. Pemasok Q menawarkan $95 dengan biaya cacat dan keterlambatan $10 per unit. Berapa TCO per unit pemasok yang lebih murah secara total?", 103, 0.5,
                      "P = 100 + 3 = 103, Q = 95 + 10 = 105. P lebih murah secara total walaupun harganya lebih mahal.", "$")]),
        ], p="P")

    # ===== 7. SRM =====
    out["n-srm"] = L("n-srm", "Supplier relationship management", "Spektrum hubungan, adversarial lawan kemitraan",
        f"<p>SRM adalah pendekatan sistematis mengelola hubungan dengan pemasok supaya nilainya terbesar bagi kedua pihak. {mark('Makin ke kanan spektrumnya, makin tinggi kepercayaan, integrasi, dan berbagi informasi')}.</p>",
        [
            cs(ubin([("Transaksional", "jual-beli per transaksi", "<p>Fokus harga, kontrak pendek.</p>"),
                     ("Kerja sama", "kontrak menengah", "<p>Kontrak jangka menengah, volume dan harga disepakati.</p>"),
                     ("Kemitraan", "jangka panjang", "<p>Hubungan jangka panjang, berbagi informasi dan perbaikan bersama.</p>"),
                     ("Aliansi strategis", "integrasi tinggi", "<p>Integrasi tinggi, investasi dan pengembangan produk bersama.</p>")],
                    "Spektrum hubungan dengan pemasok", "spektrum"), "K"),
            cs(tabel(["Aspek", "Adversarial", "Kemitraan"], [
                ["Jumlah pemasok", "Banyak, saling bersaing", "Sedikit, terpilih"], ["Jangka kontrak", "Pendek", "Panjang"],
                ["Fokus utama", "Harga terendah", "Nilai dan biaya total"], ["Berbagi informasi", "Terbatas, tertutup", "Terbuka (forecast, rencana produksi)"],
                ["Kualitas", "Diperiksa pembeli", "Dijamin pemasok"], ["Pengembangan produk", "Oleh pembeli sendiri", "Bersama (early supplier involvement)"]],
                judul="Adversarial lawan kemitraan", kiri=[1, 2]), "K"),
            cs(kerangka("Membandingkan hubungan adversarial dan kemitraan", [
                "Definisikan keduanya dalam satu kalimat masing-masing.",
                "Bandingkan minimal tiga aspek (jumlah pemasok, fokus, berbagi informasi, kualitas).",
                "Sebut tren, yaitu bergeser ke kemitraan terutama untuk barang strategis.",
                "Kaitkan ke kasus, barang strategis cocok kemitraan, barang rutin boleh transaksional."],
                "Hubungan adversarial memperlakukan pemasok sebagai lawan tawar. Pembeli memakai banyak pemasok yang saling bersaing, kontraknya pendek, fokusnya harga terendah, dan kualitas diperiksa sendiri oleh pembeli. Hubungan kemitraan memakai sedikit pemasok terpilih dengan kontrak panjang, berbagi forecast dan rencana produksi, dan kualitas dijamin pemasok. Tren saat ini bergeser ke kemitraan, terutama untuk barang strategis, karena biaya total dan risiko pasokan lebih penting daripada selisih harga."), "K"),
        ], p="P")

    # ===== 8. scorecard =====
    srows = [["On-time delivery", "", "", "40%", ""], ["Kualitas", "", "", "40%", ""], ["Fill rate", "", "", "20%", ""], ["Total skor", None, None, "100%", ""]]
    slk = [dict(judul="On-time delivery", isi={"0,1": "46 ÷ 50", "0,2": "<b>92,0%</b>"}, src=[], ket="46 dari 50 pengiriman tepat waktu, 46 ÷ 50 = 92%."),
           dict(judul="Kualitas", isi={"1,1": "(9.700 − 97) ÷ 9.700", "1,2": "<b>99,0%</b>"}, src=[], ket="Dari 9.700 unit yang diterima, 97 cacat. (9.700 − 97) ÷ 9.700 = 99%."),
           dict(judul="Fill rate", isi={"2,1": "9.700 ÷ 10.000", "2,2": "<b>97,0%</b>"}, src=[], ket="Dikirim 9.700 dari 10.000 yang dipesan, 97%."),
           dict(judul="Skor OTD", isi={"0,4": "92 × 0,40 = <b>36,8</b>"}, src=["0,2", "0,3"], ket="Nilai dikali bobot."),
           dict(judul="Skor kualitas", isi={"1,4": "99 × 0,40 = <b>39,6</b>"}, src=["1,2", "1,3"], ket="Nilai dikali bobot."),
           dict(judul="Skor fill rate", isi={"2,4": "97 × 0,20 = <b>19,4</b>"}, src=["2,2", "2,3"], ket="Nilai dikali bobot."),
           dict(judul="Total", isi={"3,4": "<b>95,8</b>"}, src=["0,4", "1,4", "2,4"], ket="36,8 + 39,6 + 19,4 = <b>95,8</b>. Skor ≥ 90, jadi supplier X masuk <b>kategori A</b>, preferred supplier yang dipertahankan.")]
    out["n-scorecard"] = L("n-scorecard", "KPI pemasok dan supplier scorecard", "Supplier X, kuartal I",
        f"<p>Setelah dipilih, pemasok dinilai rutin. {mark('Scorecard menggabungkan beberapa KPI pemasok menjadi satu skor berbobot')} lalu menentukan kategori pemasok.</p>",
        [
            cs(tabel(["KPI", "Rumus", "Mengukur"], [
                ["On-time delivery", r"\(\dfrac{\text{pengiriman tepat waktu}}{\text{total pengiriman}} \times 100\%\)", "Ketepatan waktu"],
                ["Tingkat kualitas", r"\(\dfrac{\text{diterima} - \text{cacat}}{\text{diterima}} \times 100\%\)", "Kualitas, bisa juga dalam PPM cacat"],
                ["Fill rate", r"\(\dfrac{\text{jumlah dikirim}}{\text{jumlah dipesan}} \times 100\%\)", "Kelengkapan pesanan"],
                ["Lead time", "tanggal diterima − tanggal PO", "Makin pendek dan stabil makin baik"],
                ["Price variance", r"\(\dfrac{\text{harga aktual} - \text{harga standar}}{\text{harga standar}}\)", "Kestabilan harga"],
                ["Responsivitas", "waktu respons terhadap keluhan atau perubahan pesanan", "Fleksibilitas pemasok"]], judul="Enam KPI evaluasi pemasok", kiri=[2]), "K"),
            kartu_soal("Supplier X", ["Data supplier X kuartal I adalah <b>50 pengiriman, 46 tepat waktu</b>; <b>dipesan 10.000 unit, dikirim 9.700 unit</b>; dan <b>97 unit cacat</b>. Bobot KPI adalah on-time delivery 40%, kualitas 40%, dan fill rate 20%. Kategori A untuk skor ≥ 90, B untuk 75–89, C untuk di bawah 75."],
                       ditanya=["Hitung nilai ketiga KPI.", "Hitung total skor dan tentukan kategori supplier X."]),
            tahap("score", ["KPI", "Perhitungan", "Nilai", "Bobot", "Skor"], srows, slk, judul="Supplier scorecard", sorot=[3]),
            cs(tabel(["Kategori", "Skor", "Tindakan"], [["A", "≥ 90", "Preferred supplier, dipertahankan"], ["B", "75–89", "Perlu rencana perbaikan"], ["C", "< 75", "Evaluasi ulang atau ganti supplier"]],
                     judul="Kategori pemasok (batas bisa berbeda tiap perusahaan)"), "O"),
            latihan([("Harga standar $50, harga aktual $53. Berapa price variance-nya (%)?", 6, 0.05, "(53 − 50) ÷ 50 = 0,06 = 6%. Positif berarti lebih mahal dari standar.", "%"),
                     ("Supplier Y punya OTD 85%, kualitas 95%, fill rate 90% dengan bobot yang sama. Berapa skornya?", 0.4 * 85 + 0.4 * 95 + 0.2 * 90, 0.05, "0,4 × 85 + 0,4 × 95 + 0,2 × 90 = 90, masuk kategori A.", "")]),
        ], p="P")

    # ===== 9. supplier development, e-procurement, etika =====
    out["n-sd"] = L("n-sd", "Supplier development, e-procurement, dan etika", "Teori penutup pengadaan",
        f"<p>Pembeli tidak hanya menilai pemasok, tetapi juga ikut membuatnya lebih baik. {mark('Supplier development menaikkan kemampuan pemasok supaya kedua pihak sama-sama untung')}.</p>",
        [
            cs(ubin([("Pelatihan", "transfer teknologi", "<p>Melatih SDM pemasok dan berbagi know-how.</p>"),
                     ("Perbaikan kualitas", "lean, Six Sigma", "<p>Audit serta program lean atau Six Sigma bersama.</p>"),
                     ("Dukungan investasi", "peralatan, tooling", "<p>Bantuan peralatan, tooling, atau pembiayaan.</p>"),
                     ("Berbagi informasi", "forecast", "<p>Forecast dan rencana produksi dibagikan lebih awal.</p>"),
                     ("Insentif", "kontrak panjang", "<p>Kontrak jangka panjang dan supplier award.</p>")],
                    "Lima bentuk supplier development", "grid", bawah="Contohnya Toyota membina pemasoknya lewat asosiasi pemasok dan pendampingan Toyota Production System."), "K"),
            cs(ubin([("e-Catalog", "harga disepakati", "<p>Daftar barang dan harga yang sudah disepakati, tinggal pesan online.</p>"),
                     ("e-Tendering", "tender elektronik", "<p>Pengumuman, pemasukan, dan evaluasi penawaran secara elektronik.</p>"),
                     ("e-Auction", "lelang terbalik", "<p>Pemasok bersaing menurunkan harga.</p>"),
                     ("e-Invoicing", "tagihan elektronik", "<p>Tagihan dan pembayaran elektronik, lebih cepat dicocokkan.</p>")],
                    "E-procurement", "grid", bawah="Manfaatnya efisiensi waktu dan biaya, transparansi, serta jejak audit yang jelas. Di Indonesia, pengadaan pemerintah memakai SPSE (LPSE) untuk tender elektronik dan e-Katalog yang dikelola LKPP."), "K"),
            pr(tabel(["Etika pengadaan", "Sustainable procurement"], [
                ["Hindari konflik kepentingan", "Lingkungan, yaitu emisi, limbah, bahan daur ulang"],
                ["Tolak suap dan gratifikasi", "Sosial, yaitu upah layak, K3, tanpa pekerja anak"],
                ["Jaga kerahasiaan penawaran pemasok", "Ekonomi lokal, beri kesempatan UMKM dan pemasok lokal"],
                ["Perlakukan semua pemasok adil dan transparan", "Standar, utamakan pemasok yang memenuhi standar keberlanjutan"]],
                judul="Etika dan pengadaan berkelanjutan (panduan internasional ISO 20400:2017)", kiri=[0, 1]), "O"),
            cs(kerangka("Esai e-procurement atau supplier development", [
                "Definisi singkat konsepnya.",
                "Sebut bentuknya (empat jenis e-procurement atau lima bentuk supplier development).",
                "Manfaat untuk kasus di soal, minimal dua.",
                "Satu contoh penerapan (LPSE dan e-Katalog LKPP, atau Toyota).",
                "Penutup berupa rekomendasi untuk perusahaan di soal."],
                "E-procurement adalah pemanfaatan internet dan sistem informasi untuk menjalankan pengadaan secara elektronik. Bentuknya meliputi e-catalog, e-tendering, e-auction, dan e-invoicing. Bagi perusahaan di kasus, e-procurement mempercepat proses dari permintaan sampai pembayaran, membuat penawaran lebih transparan, dan meninggalkan jejak audit yang jelas. Pemerintah Indonesia sudah memakai LPSE untuk tender elektronik dan e-Katalog LKPP untuk pembelian rutin. Karena itu perusahaan disarankan memulai dari e-catalog untuk barang rutin, lalu e-tendering untuk pembelian bernilai besar."), "K"),
        ], p="P")
    return out
