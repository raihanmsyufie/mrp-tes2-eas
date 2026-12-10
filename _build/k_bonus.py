from k_umum import *
import mrp, soal


def dana_tabel(D, P, kode, judul, satuan="$"):
    N = P["minggu"]
    minggu = sorted({int(t) for k in kode for t in D[k].keys()})
    head = ["Barang", "Komponen biaya"] + [("Lewat" if t == 0 else str(t)) for t in minggu] + ["Jumlah"]
    rows = []
    tot = {t: 0 for t in minggu}
    for k in kode:
        b = D[k]
        nm = f"{k} · {P['items'][k]['nama']}"
        for lab, key in [("Harga × pesanan", "beli"), ("Biaya pesan", "pesan"), ("Biaya perakitan", "rakit"), ("Biaya simpan", "simpan")]:
            vals = [b.get(str(t), {}).get(key, 0) for t in minggu]
            if not any(vals):
                continue
            rows.append([nm, lab] + [rb(round(v, 2)) if v else "" for v in vals] + [rb(round(sum(vals), 2))])
            nm = ""
        vals = [b.get(str(t), {}).get("total", 0) for t in minggu]
        for t, v in zip(minggu, vals):
            tot[t] += v
        rows.append(["", "<b>Dana</b>"] + [f"<b>{rb(round(v, 2))}</b>" if v else "" for v in vals] + [f"<b>{rb(round(sum(vals), 2))}</b>"])
    if len(kode) > 1:
        rows.append(["<b>Semua barang</b>", "<b>Dana per minggu</b>"] + [f"<b>{rb(round(tot[t], 2))}</b>" for t in minggu] + [f"<b>{rb(round(sum(tot.values()), 2))}</b>"])
    return tabel(head, rows, judul=f"{judul} ({satuan})", kiri=[0, 1], sorot=[len(rows) - 1])


def babak():
    L_ = []
    # ---------------- Tes II 2025 ----------------
    P = soal.COFFEE
    D = H["COFFEE_dana"]
    L_.append(L("b-tes25-1", "Tes II 2025 no 1, coffee table", "Soal 40 poin · struktur produk, MRP penjepit, biaya total",
        "<p>Perusahaan membuat coffee table. Satu meja butuh 1 atasan, 1/8 galon cat, 1/16 galon lem, dan 1 perakit dasar. Satu perakit dasar butuh 4 kaki, 2 penjepit pendek, dan 2 penjepit panjang. Satu kaki butuh 1 tutup penjepit. Gudang hanya punya 10 galon lem. Semua bahan LFL kecuali tutup (satuan ribuan), cat dan lem (satuan galon). Waktu tunggu semua 1 minggu. Pesanan 640 meja di minggu 8 dan 400 meja di minggu 11.</p>",
        [
            pohon(P, judul="a. Struktur produk coffee table", cat="Cat dan lem berupa pecahan galon per meja. Kebutuhannya dibulatkan ke galon utuh saat dipesan."),
            mrp.blok_mrp(P, "b. Catatan MRP coffee table", id_="b-coffee"),
            cerita("Penjepit pendek dan panjang sama-sama 2 per perakit dasar. Perakit dasar dilepas 640 di minggu 6 dan 400 di minggu 9, jadi <b>penjepit dibutuhkan 1.280 di minggu 6 dan 800 di minggu 9, lalu dipesan di minggu 5 dan minggu 8</b>. Tutup penjepit dipesan dalam ribuan, jadi kebutuhan 2.560 dipesan 3.000 dan sisanya 440 menutup sebagian kebutuhan kedua."),
            dana_tabel(D, P, ["JP", "JL"], "c. Biaya penjepit, dibayar di minggu pesanan dilepas"),
            catat("<p class='j'><b>Penjepit pendek perlu $1.290 di minggu 5 dan $810 di minggu 8 (total $2.100). Penjepit panjang perlu $650 di minggu 5 dan $410 di minggu 8 (total $1.060).</b> Total untuk kedua penjepit $3.160. Biaya simpan nol karena LFL tidak menyisakan persediaan.</p>", "Kalimat jawaban"),
            jebak(["Biaya set up dibayar sekali per pesanan ($10), sedangkan biaya perakitan per unit.", "Cat 1/8 galon × 640 meja = 80 galon. Lem 1/16 × 640 = 40 galon, dikurangi stok 10 jadi 30 galon."]),
        ]))
    L_.append(L("b-tes25-teori", "Tes II 2025 no 2 sampai 4", "Pemilihan pemasok, distribusi, SCOR",
        "<p>Tiga soal uraian, masing-masing 25 poin. Kerangka jawabannya diambil dari babak 2, 3, dan 4.</p>",
        [
            kartu("No 2, ElectroCraft memilih pemasok darurat", ol([
                "Sebut tiga kriteria Dickson teratas, yaitu kualitas (3,5), delivery (3,4), performance history (3,0). Harga (2,8) bukan yang utama.",
                "Supplier A unggul di harga dan delivery, lemah di kualitas dan reputasi. Supplier B unggul di kualitas dan reputasi, lemah di harga dan waktu kirim.",
                "Produk edisi khusus akhir tahun membawa nama merek, jadi risiko kualitas buruk lebih mahal dari selisih harga.",
                "Keputusan, <b>Supplier B sebagai pemasok utama</b>, Supplier A sebagai cadangan untuk komponen yang tidak kritis, dengan inspeksi ketat.",
                "Sebut langkah jangka panjang, yaitu menambah pemasok cadangan supaya tidak bergantung pada satu pemasok."])),
            kartu("No 3, FastFresh distribusi makanan organik", ol([
                "Biaya antarpulau tinggi, gunakan gudang regional atau cross-dock di pulau tujuan dan konsolidasi muatan.",
                "Kerusakan 8%, gunakan cold chain, kemasan pelindung, pemantauan suhu IoT, dan FIFO.",
                "Permintaan fluktuatif dengan umur simpan pendek, gunakan JIT dan VMI dengan pengecer serta peramalan bersama.",
                "Ramah lingkungan, gunakan kendaraan rendah emisi, rute dioptimalkan dengan TMS, dan kemasan yang bisa dipakai ulang."])),
            kartu("No 4, Perusahaan X dan SCOR", ol([
                "Masalah ada di proses <b>Deliver</b>. KPI utama yang diubah adalah on-time delivery (85% lawan 98%), lead time pemrosesan gudang (3 hari), dan persentase pesanan melewati batas (20%).",
                "Intervensi, perbaiki proses gudang (WMS, picking dan packing terjadwal), tetapkan batas waktu proses, dan atur SLA dengan kurir pihak ketiga.",
                "Benchmarking eksternal terhadap kompetitor 98% menunjukkan kesenjangan 13 poin persentase, lalu praktik terbaiknya ditiru dan dipantau tiap bulan."])),
        ]))

    # ---------------- EAS 2025 ----------------
    P = soal.Z25
    D = H["Z25_dana"]
    L_.append(L("b-eas25-1", "EAS 2025 B1, produk Z dan komponen U", "Soal 40 poin · ada pesanan terlambat",
        "<p>Produk Z dirakit dari 2 X dan 3 Y. Satu X terdiri dari 1 U dan 2 V, satu V terdiri dari 2 U, satu Y terdiri dari 1 U dan 4 W. Z harus tersedia 200 di minggu 8 dan 300 di minggu 15. Waktu tunggu Z 2, X 2, Y 1, U 3, V 1, W 2. Ukuran pesanan Z, X, Y LFL, U 100, V 150, W 125. Stok Z 30 dan Y 25. U, V, W dibeli seharga $4, $7, $5, biaya pesan $45, $50, $65, biaya simpan $0,2 per unit per bulan.</p>",
        [
            pohon(P, judul="a. Struktur produk Z", llc={"U": 3}, cat="U muncul di bawah X, Y, dan V. Kode levelnya 3 karena V ada di level 2."),
            mrp.blok_mrp(P, "b. Jadwal produksi, urut kode level", id_="b-z25"),
            kartu("Pesanan terlambat", "<p class='j'>V dilepas 750 di minggu 3, jadi U dibutuhkan 2 × 750 = 1.500 di minggu 3. Waktu tunggu U 3 minggu sehingga pesanannya harus dilepas di minggu 0, <b>sebelum rencana dimulai</b>. Di jawaban tulis bahwa 1.500 U harus segera dipesan (terlambat) atau jadwal V dan X dimajukan pemasoknya.</p>", "jebak"),
            dana_tabel(D, P, ["U"], "c. Dana untuk komponen U, bayar saat pesan, simpan $0,05 per unit per minggu"),
            catat("<p class='j'><b>Dana untuk U disediakan di minggu 0 (terlambat) $6.045, minggu 1 $1.645, minggu 2 $2.045, minggu 7 $9.648,75, minggu 8 $2.448,75, dan minggu 9 $3.648,75</b>, ditambah biaya simpan kecil di minggu persediaan tersisa.</p>", "Kalimat jawaban"),
        ]))
    mt = H["metallo"]; el = H["electro"]
    L_.append(L("b-eas25-234", "EAS 2025 B2 sampai B4", "Skor berbobot MetalloTech, logistik FreshSnack, KPI ElectroMart",
        "<p>Tiga soal 25 poin. B2 dan B4 berupa hitungan singkat, B3 berupa uraian.</p>",
        [
            tabel(["Supplier", "Kualitas (0,4)", "Delivery (0,3)", "Harga (0,2)", "Komunikasi (0,1)", "Skor total"], [
                ["A", 9, 8, 7, 9, rb(round(mt["A"], 2))], ["B", 8, 9, 9, 7, f"<b>{rb(round(mt['B'], 2))}</b>"], ["C", 7, 7, 8, 8, rb(round(mt["C"], 2))]], judul="B2. Skor berbobot MetalloTech", sorot=[1]),
            catat("<p class='j'><b>Supplier B dipilih sebagai pemasok utama (8,4)</b>, Supplier A cadangan (8,3). Pertimbangan tambahan menurut Dickson adalah posisi keuangan pemasok (stabilitas jangka panjang) dan performance history, ditambah risiko pasokan kalau hanya bergantung pada satu pemasok.</p>"),
            kartu("B3. FreshSnack", "<p class='j'><b>Internal</b>, yaitu overstock di gudang pusat, perpindahan antargudang 3 hari yang menghentikan produksi, dan kerusakan produk naik ke 4% di penyimpanan. <b>Eksternal</b>, yaitu keterlambatan distribusi ke 40 toko, permintaan ritel fluktuatif, dan kerusakan selama pengiriman. Strategi penyimpanan yang cocok adalah <b>VMI</b> (pengecer berbagi data, pemasok mengatur stok) dan <b>cross-docking</b> (barang dari pabrik langsung diteruskan ke toko tanpa disimpan lama).</p>"),
            tabel(["KPI", "Hitungan", "Hasil", "Tafsiran"], [["Inventory turnover", "2.400 juta / 600 juta", f"{rb(el['ito'])} kali per kuartal", "Persediaan berputar 4 kali"], ["OFR", "1.700 / 2.000", pct(el["ofr"]), "15% pesanan tidak tepat waktu"], ["Lead time", "6 hari lawan target 4", "lebih lambat 2 hari (50%)", "Responsivitas buruk"]], judul="B4. ElectroMart"),
            catat("<p class='j'>Rekomendasi untuk KPI terendah, percepat pemrosesan pesanan dan pengiriman (otomatisasi gudang, mitra logistik lebih cepat) supaya lead time turun ke 4 hari dan OFR ikut naik.</p>"),
        ]))

    # ---------------- EAS 2024 ----------------
    P = soal.AUDIO
    D = H["AUDIO_dana"]
    L_.append(L("b-eas24-1", "EAS 2024 no 1, COMPO dan DECK", "Soal 50 poin · dua produk akhir, dana per minggu",
        "<p>COMPO dibutuhkan 100 di minggu 8, DECK 150 di minggu 5. COMPO = 2 E + 3 C, DECK = 2 C + 1 D + 1 E, C = 2 D + 1 E. Stok awal COMPO 15, DECK 5, C 50, D 60, E 30. Waktu tunggu COMPO dan DECK 2 minggu, C, D, E 1 minggu. D dan E dibeli seharga $4 dan $5, biaya pesan $50 dan $65, simpan $0,2 per unit per minggu, <b>pembayaran saat pesan</b>.</p>",
        [
            pohon(P, akar=["CO", "DE"], judul="Struktur produk dua produk akhir", llc={"D": 2, "E": 2}),
            mrp.blok_mrp(P, "Catatan MRP COMPO dan DECK", id_="b-audio"),
            cerita("D dan E punya tiga induk sekaligus (COMPO, DECK, C). Karena itu keduanya diberi kode level 2 dan dihitung paling akhir, setelah <b>semua</b> kebutuhan dari tiga induk terkumpul per minggu."),
            dana_tabel(D, P, ["D", "E"], "Uang yang disediakan tiap akhir minggu"),
            catat("<p class='j'><b>Uang yang disediakan, minggu 1 $2.863, minggu 2 $1.420, minggu 4 $3.430, dan minggu 5 $915</b>, total $8.628.</p>", "Kalimat jawaban"),
        ]))
    L_.append(L("b-eas24-234", "EAS 2024 no 2 sampai 4", "PT AMI, PT Maju Sejahtera, PT NRI",
        "<p>Tiga soal uraian 25 poin. Kerangkanya diambil dari babak 2, 3, dan 4.</p>",
        [
            kartu("No 2, PT AMI (pengadaan smartphone)", ol([
                "Prosedur ideal mengikuti pembelian rutin dengan dokumen terstruktur, yaitu PR atau MR berisi spesifikasi teknis lengkap, PO yang memuat spesifikasi dan terms and conditions, monitoring, incoming inspection, lalu pembayaran.",
                "Spesifikasi dijaga lewat data barang dan pemasok yang terpelihara serta sertifikasi pemasok (ISO 9000).",
                "E-procurement diterapkan bertahap, yaitu e-catalogue, seleksi awal pemasok, e-tender atau e-auction, lalu private exchange untuk PO dan pembayaran."])),
            kartu("No 3, PT Maju Sejahtera (susu)", ol([
                "Penyimpanan, gudang berpendingin, FIFO, pemeriksaan kualitas saat penerimaan, pemantauan suhu dengan IoT, dan JIT supaya susu mentah tidak lama disimpan.",
                "Distribusi, gudang regional atau cross-dock dekat Semarang dan Medan, pengiriman ke Jakarta dan Surabaya di luar jam sibuk dengan rute TMS dan GPS, armada berpendingin."])),
            kartu("No 4, PT NRI (beton pracetak)", ol([
                "Akar masalah, kapasitas produksi tidak fleksibel (pengiriman tertunda 20%), ketergantungan pada satu pemasok (pasokan turun 30%), dan pengendalian kualitas lemah (15% gagal uji).",
                "Lean supply chain, hilangkan pemborosan dengan produksi terjadwal (level schedule), tambah pemasok cadangan dan kemitraan, quality at source dengan inspeksi di tiap tahap.",
                "Dampaknya ke KPI, on-time delivery naik, tingkat cacat (DPMO) turun, dan lead time lebih pendek."])),
        ]))

    # ---------------- EAS 2021 ----------------
    P = soal.Z21
    D = H["Z21_dana"]
    oem = H["oem"]
    L_.append(L("b-eas21", "EAS 2021, produk Z dan benchmark OEM", "Kasus A (CPMK5) dan Kasus B (CPMK8)",
        "<p>Kasus A sama dengan EAS 2025 B1, bedanya V tidak terdiri dari U sehingga tidak ada pesanan terlambat. Kasus B meminta benchmark perusahaan sepeda motor (OEM) selama 52 minggu.</p>",
        [
            mrp.blok_mrp(P, "Kasus A, catatan MRP produk Z", id_="b-z21"),
            dana_tabel(D, P, ["U", "V", "W"], "Kasus A d. Dana untuk U, V, W"),
            tabel(["Ukuran", "Rumus", "OEM", "Benchmark"], [
                ["Total persediaan", "bahan + WIP + barang jadi", "$45.000", "$55.000"],
                ["Persentase aset di persediaan", "persediaan ÷ total aset", pct(oem["oem"]["pct_aset"], 2), pct(oem["ben"]["pct_aset"], 2)],
                ["Inventory turnover", "biaya penjualan ÷ persediaan", rb(oem["oem"]["ito"]), rb(oem["ben"]["ito"])],
                ["Weeks of supply", "persediaan ÷ (biaya penjualan ÷ 52)", rb(round(oem["oem"]["wos"], 2)) + " minggu", rb(round(oem["ben"]["wos"], 2)) + " minggu"]],
                judul="Kasus B no 3, ukuran kinerja Heizer dan Render"),
            kartu("Sumber ukuran", "<p class='j'>Tiga ukuran ini berasal dari Heizer dan Render (bab rantai pasok), di luar PPT 2026. Yang mirip di PPT adalah inventory turnover dan days of inventory.</p>"),
            catat("<p class='j'><b>Perusahaan benchmark lebih baik</b>. Persediaannya hanya 9,17% dari aset (OEM 12,86%), berputar 17 kali setahun (OEM 16 kali), dan cukup untuk 3,06 minggu (OEM 3,25 minggu). OEM perlu menurunkan persediaan, terutama barang setengah jadi.</p>"),
            kartu("Kasus B no 1 dan 2", "<p class='j'>Jawaban no 1 memakai lima tujuan pengukuran (babak 4.1). Jawaban no 2 memakai lima proses SCOR, yaitu Plan, Source, Make, Deliver, Return (babak 4.2).</p>"),
        ]))

    # ---------------- Tes II 2023/2024 ----------------
    P = soal.MEUBEL
    D = H["MEUBEL_dana"]
    L_.append(L("b-tes2324", "Tes II 2023/2024 no 3, meja kursi tamu", "Ada persediaan pengaman dan dua ukuran lot",
        "<p>Satu set meja kursi tamu terdiri dari 1 meja dan 4 kursi. Meja = alas A (1) + kaki (4). Alas A = kayu (2) + kaca (1). Kursi = alas B (1) + kaki (4) + sandaran (1). Alas B = kayu (2) + kain (2). Kaki = kayu (1). Sandaran = kain (1) + busa (1). Permintaan 100 set di minggu 7 dan 150 set di minggu 12. Ditanya jadwal kayu dan uang untuk kayu seharga $5.</p>",
        [
            tabel(["", "Set", "Meja", "Kursi", "Alas A", "Alas B", "Kaki", "Sandaran", "Kayu", "Kaca", "Kain", "Busa"], [
                ["Persediaan", "–", 20, 30, "–", 20, "–", 25, "–", "–", "–", 30], ["Pengaman", "–", "–", "–", "–", 15, "–", 15, "–", "–", "–", 25],
                ["Waktu tunggu", 1, 2, 1, 1, 2, 2, 1, 1, 3, 2, 1], ["Ukuran lot", "LFL", "LFL", "LFL", 50, "LFL", 100, "LFL", 100, "LFL", "LFL", "LFL"]], judul="Data soal"),
            pohon(P, judul="Struktur produk", llc={"KY": 3, "KA": 2}),
            mrp.blok_mrp(P, "Catatan MRP lengkap", id_="b-meubel"),
            dana_tabel(D, P, ["KY"], "Uang untuk kayu, bayar saat pesan"),
            catat("<p class='j'><b>Kayu dipesan 400 di minggu 1, 2.400 di minggu 2, 600 di minggu 6, dan 3.900 di minggu 7. Uang yang disediakan $2.000, $12.000, $3.000, dan $19.500.</b></p>", "Kalimat jawaban"),
            kartu("Catatan kunci dosen", "<p class='j'>Jadwal kayu di kunci dosen sama persis dengan hasil di atas. Satu angka berbeda, yaitu uang minggu 1 ditulis $1.600 (sama dengan 320 × $5, kebutuhan netonya), padahal yang dipesan 400 karena lot kelipatan 100 sehingga seharusnya $2.000. Kaca juga dibutuhkan 100 di minggu 3 dengan waktu tunggu 3, jadi pesanannya terlambat.</p>", "jebak"),
        ]))
    return dict(judul="Bonus · Soal ujian lama", nomor="B", langkah=L_)
