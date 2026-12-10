from k_umum import *
from k_umum import kartu_soal
import mrp, soal


def dana_ringkas(D, P, kode, judul, satuan="$"):
    N = P["minggu"]
    minggu = sorted({int(t) for k in kode for t in D[k].keys()})
    head = ["Barang"] + [("Lewat" if t == 0 else str(t)) for t in minggu] + ["Jumlah"]
    rows, tot = [], {t: 0 for t in minggu}
    for k in kode:
        vals = [D[k].get(str(t), {}).get("total", 0) for t in minggu]
        for t, v in zip(minggu, vals):
            tot[t] += v
        rows.append([f"{k} · {P['items'][k]['nama']}"] + [rb(round(v, 2)) if v else "" for v in vals] + [rb(round(sum(vals), 2))])
    if len(kode) > 1:
        rows.append(["<b>Semua barang</b>"] + [f"<b>{rb(round(tot[t], 2))}</b>" for t in minggu] + [f"<b>{rb(round(sum(tot.values()), 2))}</b>"])
    return tabel(head, rows, judul=f"{judul} ({satuan})", kiri=[0], sorot=[len(rows) - 1])


def babak():
    L_ = []
    # ---------------- Coffee table ----------------
    P = soal.COFFEE
    L_.append(L("b-coffee", "Coffee table", "Keluar di Tes II 2025 · nomor 1, nilai 40",
        "<p>Soal MRP dengan bahan berupa pecahan galon dan tutup penjepit yang dipesan per ribuan. Yang ditanya cukup penjepit pendek dan panjang, tetapi seluruh catatan MRP tetap ditampilkan supaya alurnya utuh.</p>",
        [
            kartu_soal("Coffee table", ["Perusahaan membuat <b>coffee table</b>. Setiap coffee table memerlukan <b>1 atasan, 1/8 galon cat, 1/16 galon lem, dan 1 perakit dasar</b>. Setiap perakit dasar memerlukan <b>4 kaki, 2 penjepit pendek, dan 2 penjepit panjang</b>. Setiap kaki memerlukan <b>sebuah tutup penjepit</b>.",
                "Saat ini di gudang hanya terdapat <b>10 galon lem</b>. Semua bahan (kecuali tutup penjepit, cat, dan lem) dipesan dengan satuan <b>lot for lot</b>. <b>Tutup dipesan dalam satuan ribuan, cat dan lem dalam satuan galon.</b> Waktu tunggu masing-masing <b>1 minggu</b>.",
                "Jadwalkan pengiriman pesanan yang diperlukan untuk memproduksi <b>640 coffee table pada minggu ke-8</b> dan <b>400 pada minggu ke-11</b>. Biaya perakitan, biaya pesan, dan biaya simpan masing-masing subkomponen sebagai berikut."],
                tabel=[("", ["Subkomponen", "Biaya perakitan/unit ($)", "Biaya set up ($)", "Biaya simpan/minggu ($)"], [["Coffee table", 2, 20, "0,5"], ["Perakitan dasar", 1, 15, "0,5"], ["Penjepit pendek", 1, 10, "0,25"], ["Penjepit panjang", "0,5", 10, "0,5"], ["Kaki", 1, 5, "0,25"], ["Tutup penjepit", "0,25", 10, "0,1"]])],
                ditanya=["Buat struktur produknya.", "Buat rencana kebutuhan bahan untuk penjepit pendek dan penjepit panjang.", "Tentukan biaya total yang harus disediakan, dan kapan waktunya, untuk penjepit pendek dan penjepit panjang."]),
            pohon(P, judul="a. Struktur produk coffee table", cat="Cat dan lem berupa pecahan galon per meja. Kebutuhannya dibulatkan ke galon utuh saat dipesan."),
            mrp.blok_mrp(P, "b. Catatan MRP coffee table", id_="b-coffee"),
            cerita("Penjepit pendek dan panjang sama-sama 2 per perakit dasar. Perakit dasar dilepas 640 di minggu 6 dan 400 di minggu 9, jadi <b>penjepit dibutuhkan 1.280 di minggu 6 dan 800 di minggu 9, lalu dipesan di minggu 5 dan minggu 8</b>. Tutup penjepit dipesan dalam ribuan, jadi kebutuhan 2.560 dipesan 3.000 dan sisanya 440 menutup sebagian kebutuhan kedua."),
            mrp.blok_dana(P, soal.COFFEE_BIAYA, judul="c. Biaya penjepit, dibayar di minggu pesanan dilepas", id_="b-coffee-dana"),
            catat("<p class='j'><b>Penjepit pendek perlu $1.290 di minggu 5 dan $810 di minggu 8 (total $2.100). Penjepit panjang perlu $650 di minggu 5 dan $410 di minggu 8 (total $1.060).</b> Total untuk kedua penjepit $3.160. Biaya simpan nol karena LFL tidak menyisakan persediaan.</p>", "Kalimat jawaban"),
            jebak(["Biaya set up dibayar sekali per pesanan ($10), sedangkan biaya perakitan per unit.", "Cat 1/8 galon × 640 meja = 80 galon. Lem 1/16 × 640 = 40 galon, dikurangi stok 10 jadi 30 galon."]),
        ]))
    L_.append(L("b-uraian25", "ElectroCraft, FastFresh, Perusahaan X", "Keluar di Tes II 2025 · nomor 2 sampai 4, nilai masing-masing 25",
        "<p>Tiga soal uraian tentang pemilihan pemasok, distribusi, dan SCOR. Tiap soal ditulis utuh lalu diikuti kerangka jawabannya.</p>",
        [
            kartu_soal("ElectroCraft", ["<b>ElectroCraft</b> (perusahaan elektronik kecil) hendak memproduksi speaker bluetooth edisi khusus untuk kampanye akhir tahun. <b>Pemasok utama mengalami gangguan operasional akibat bencana alam.</b> Dua pemasok alternatif tersedia.",
                "<b>Supplier A</b>, harga murah dan pengiriman cepat, tetapi kualitas dan reputasi diragukan. <b>Supplier B</b>, reputasi sangat baik dan kualitas premium, tetapi harga tinggi dan pengiriman lebih lambat. Skor kriteria Dickson yang dipakai adalah kualitas 3,5, delivery 3,4, performance history 3,0, warranties 2,8, price 2,8, technical capability 2,8, dan seterusnya sampai reciprocal arrangements 0,6."],
                ditanya=["Sebagai tim pengadaan, buat keputusan pemilihan pemasok memakai prinsip manajemen pengadaan yang efektif. Gunakan penilaian berdasarkan kriteria Dickson dan berikan argumen berdasarkan risiko dan tujuan jangka panjang perusahaan."]),
            kartu("Kerangka jawaban ElectroCraft", ol([
                "Sebut tiga kriteria Dickson teratas, yaitu kualitas (3,5), delivery (3,4), performance history (3,0). Harga (2,8) bukan yang utama.",
                "Supplier A unggul di harga dan delivery, lemah di kualitas dan reputasi. Supplier B unggul di kualitas dan reputasi, lemah di harga dan waktu kirim.",
                "Produk edisi khusus membawa nama merek, jadi risiko kualitas buruk lebih mahal dari selisih harga.",
                "Keputusan, <b>Supplier B sebagai pemasok utama</b>, Supplier A sebagai cadangan untuk komponen yang tidak kritis, dengan inspeksi ketat.",
                "Jangka panjang, tambah pemasok cadangan supaya tidak bergantung pada satu pemasok."]), "catat"),
            kartu_soal("FastFresh", ["<b>FastFresh</b> adalah produsen makanan organik yang ingin memperluas penjualan ke seluruh Indonesia. Kendalanya, <b>biaya transportasi antarpulau sangat tinggi</b>, <b>tingkat kerusakan barang selama distribusi 8%</b>, dan <b>permintaan sangat fluktuatif</b> karena makanan organik bermasa simpan pendek."],
                ditanya=["Sebagai konsultan logistik, usulkan strategi distribusi dan penyimpanan yang kreatif dan berkelanjutan agar FastFresh dapat menurunkan biaya transportasi dan kerusakan barang, menjaga fleksibilitas memenuhi permintaan yang fluktuatif, dan tetap ramah lingkungan."]),
            kartu("Kerangka jawaban FastFresh", ol([
                "Biaya antarpulau tinggi, pakai gudang regional atau cross-dock di pulau tujuan dan konsolidasi muatan.",
                "Kerusakan 8%, pakai cold chain, kemasan pelindung, pemantauan suhu IoT, dan FIFO.",
                "Permintaan fluktuatif dengan umur simpan pendek, pakai JIT dan VMI dengan pengecer serta peramalan bersama.",
                "Ramah lingkungan, pakai kendaraan rendah emisi, rute yang dioptimalkan dengan TMS, dan kemasan pakai ulang."]), "catat"),
            kartu_soal("Perusahaan X", ["<b>Perusahaan X</b>, produsen kosmetik lokal, menemukan bahwa hanya <b>85% pesanan online dikirim tepat waktu</b>, sedangkan kompetitor utamanya mencapai <b>98%</b>. Mereka memakai gudang sendiri dan kurir pihak ketiga. Setelah analisis, <b>lead time pemrosesan gudang rata-rata 3 hari</b> dan <b>20% pesanan diproses melewati batas waktu</b>."],
                ditanya=["Dengan pendekatan SCOR, identifikasi indikator kinerja utama yang harus diubah, intervensi yang diperlukan, dan bagaimana benchmarking membantu meningkatkan performa Perusahaan X."]),
            kartu("Kerangka jawaban Perusahaan X", ol([
                "Masalah ada di proses <b>Deliver</b> SCOR. KPI utamanya on-time delivery (85% lawan 98%), lead time pemrosesan gudang (3 hari), dan persentase pesanan melewati batas (20%).",
                "Intervensi, perbaiki proses gudang (WMS, picking dan packing terjadwal), tetapkan batas waktu proses, dan atur SLA dengan kurir pihak ketiga.",
                "Benchmarking eksternal terhadap kompetitor 98% menunjukkan kesenjangan 13 poin persentase. Praktik terbaiknya ditiru dan dipantau tiap bulan."]), "catat"),
        ]))

    # ---------------- Produk Z dengan V berisi U ----------------
    P = soal.Z25
    D = H["Z25_dana"]
    soal_z = lambda tambahan, dit: kartu_soal("Produk Z", ["Perusahaan memproduksi produk <b>Z</b>, dirakit dari <b>2 unit komponen X dan 3 unit komponen Y</b>. Setiap unit komponen X terdiri dari <b>1 unit U dan 2 unit V</b>." + tambahan + " Setiap unit komponen Y terdiri dari <b>1 unit U dan 4 unit W</b>. Produk Z harus tersedia <b>200 unit pada minggu ke-8</b> dan <b>300 unit pada minggu ke-15</b>."],
        tabel=[("", ["Produk/komponen", "Z", "X", "Y", "U", "V", "W"], [["Lead time (minggu)", 2, 2, 1, 3, 1, 2], ["Ukuran pemesanan (unit)", "LFL", "LFL", "LFL", 100, 150, 125], ["Simpanan di gudang (unit)", 30, "", 25, "", "", ""]])], ditanya=dit)
    L_.append(L("b-z25", "Produk Z, V berisi U", "Keluar di EAS 2025 · soal B1, nilai 40 · ada pesanan terlambat",
        "<p>Komponen U dipakai di tiga tempat (X, Y, dan V), dan salah satu kebutuhannya jatuh sebelum minggu 1.</p>",
        [
            soal_z(" <b>Setiap unit komponen V terdiri dari 2 unit U.</b>", ["Buat struktur produk.", "Buat jadwal produksi subkomponen U, V, dan W.",
                    "Jika komponen U, V, W dibeli dari perusahaan lain, harga masing-masing $4, $7, $5 per unit, biaya pesan masing-masing $45, $50, $65, dan biaya simpan $0,2 per unit per bulan, tentukan berapa dana yang harus disediakan untuk membeli komponen U dan kapan waktunya."]),
            pohon(P, judul="a. Struktur produk Z", llc={"U": 3}, cat="U muncul di bawah X, Y, dan V. Kode levelnya 3 karena V ada di level 2."),
            mrp.blok_mrp(P, "b. Jadwal produksi, urut kode level", id_="b-z25"),
            kartu("Pesanan terlambat", "<p class='j'>V dilepas 750 di minggu 3, jadi U dibutuhkan 2 × 750 = 1.500 di minggu 3. Waktu tunggu U 3 minggu sehingga pesanannya harus dilepas di minggu 0, <b>sebelum rencana dimulai</b>. Di jawaban tulis bahwa 1.500 U harus segera dipesan (terlambat) atau jadwal V dan X dimundurkan.</p>", "jebak"),
            mrp.blok_dana(P, {"U": soal.Z_BIAYA["U"]}, judul="c. Dana untuk komponen U, simpan $0,2/bulan = $0,05/minggu", id_="b-z25-dana"),
            catat("<p class='j'><b>Dana untuk U disediakan di minggu 0 (terlambat) $6.045, minggu 1 $1.645, minggu 2 $2.045, minggu 7 $9.648,75, minggu 8 $2.448,75, dan minggu 9 $3.648,75</b>, ditambah biaya simpan kecil di minggu yang masih ada persediaan.</p>", "Kalimat jawaban"),
        ]))

    mt = H["metallo"]; el = H["electro"]
    L_.append(L("b-metallo", "MetalloTech, FreshSnack, ElectroMart", "Keluar di EAS 2025 · soal B2 sampai B4, nilai masing-masing 25",
        "<p>Satu soal skor berbobot, satu soal logistik, dan satu soal hitungan KPI.</p>",
        [
            kartu_soal("PT MetalloTech", ["PT MetalloTech membutuhkan pemasok baru untuk bahan baku komponen metal. Kriteria pemilihan dan bobotnya diberikan di tabel pertama. Tiga pemasok memberikan data performa dengan <b>skor 1 sampai 10</b>. Untuk harga, <b>skor lebih tinggi berarti lebih murah</b>."],
                tabel=[("Bobot kriteria", ["Kriteria", "Bobot"], [["Kualitas", "0,40"], ["Ketepatan pengiriman", "0,30"], ["Harga", "0,20"], ["Sistem komunikasi/servis", "0,10"]]),
                       ("Skor pemasok", ["Supplier", "Kualitas", "Delivery", "Harga", "Komunikasi"], [["A", 9, 8, 7, 9], ["B", 8, 9, 9, 7], ["C", 7, 7, 8, 8]])],
                ditanya=["Hitung nilai total skor masing-masing supplier (metode pembobotan langsung).", "Tentukan supplier yang harus dipilih sebagai pemasok utama.", "Berikan dua pertimbangan tambahan dari perspektif manajemen pengadaan (misalnya hubungan jangka panjang, risiko pasokan, posisi keuangan supplier, mengacu pada Dickson 1966)."]),
            tabel(["Supplier", "Perhitungan", "Skor total"], [["A", "0,4×9 + 0,3×8 + 0,2×7 + 0,1×9", rb(round(mt["A"], 2))], ["B", "0,4×8 + 0,3×9 + 0,2×9 + 0,1×7", f"<b>{rb(round(mt['B'], 2))}</b>"], ["C", "0,4×7 + 0,3×7 + 0,2×8 + 0,1×8", rb(round(mt["C"], 2))]], judul="Jawaban butir 1", sorot=[1]),
            catat("<p class='j'><b>Supplier B dipilih sebagai pemasok utama (8,4)</b>, Supplier A cadangan (8,3). Pertimbangan tambahan menurut Dickson adalah posisi keuangan pemasok (stabilitas jangka panjang) dan performance history, ditambah risiko pasokan kalau hanya bergantung pada satu pemasok.</p>"),
            kartu_soal("PT FreshSnack Indonesia", ["PT FreshSnack memproduksi makanan ringan siap makan yang dijual lewat ritel modern. Dalam 3 bulan terakhir terjadi <b>keterlambatan distribusi ke 40 toko ritel</b>, <b>tingkat kerusakan produk naik menjadi 4%</b> (biasanya 1%), <b>gudang pusat overstock</b> karena permintaan ritel berfluktuasi, dan <b>waktu tunggu pemindahan barang antargudang rata-rata 3 hari</b> sehingga produksi beberapa kali berhenti."],
                ditanya=["Identifikasi tiga masalah logistik internal dan tiga masalah logistik eksternal.", "Rekomendasikan dua strategi penyimpanan (misalnya JIT, EOQ, VMI, cross-docking) yang paling cocok untuk memperbaiki overstock dan fluktuasi permintaan."]),
            catat("<p class='j'><b>Internal</b>, yaitu overstock di gudang pusat, perpindahan antargudang 3 hari yang menghentikan produksi, dan kerusakan produk di penyimpanan. <b>Eksternal</b>, yaitu keterlambatan distribusi ke 40 toko, permintaan ritel fluktuatif, dan kerusakan selama pengiriman. Strategi penyimpanan yang cocok adalah <b>VMI</b> (pengecer berbagi data, pemasok mengatur stok) dan <b>cross-docking</b> (barang dari pabrik langsung diteruskan ke toko tanpa disimpan lama).</p>"),
            kartu_soal("PT ElectroMart", ["Data satu kuartal terakhir PT ElectroMart diberikan di tabel."],
                tabel=[("", ["Data", "Nilai"], [["Total penjualan kuartal", "Rp2.400.000.000"], ["Nilai rata-rata inventori", "Rp600.000.000"], ["Total pesanan diterima", "2.000"], ["Pesanan dipenuhi tepat waktu", "1.700"], ["Lead time aktual", "6 hari"], ["Target lead time", "4 hari"]])],
                ditanya=["Hitung inventory turnover.", "Hitung order fulfillment rate (OFR).", "Bandingkan lead time aktual dengan target, apakah responsivitasnya baik atau buruk?", "Berikan satu rekomendasi perbaikan untuk KPI yang masih rendah."]),
            tabel(["KPI", "Hitungan", "Hasil", "Tafsiran"], [["Inventory turnover", "2.400 juta / 600 juta", f"{rb(el['ito'])} kali per kuartal", "Persediaan berputar 4 kali"], ["OFR", "1.700 / 2.000", pct(el["ofr"]), "15% pesanan tidak tepat waktu"], ["Lead time", "6 hari lawan target 4", "lebih lambat 2 hari (50%)", "Responsivitas buruk"]], judul="Jawaban ElectroMart"),
            catat("<p class='j'>Rekomendasi untuk KPI terendah, percepat pemrosesan pesanan dan pengiriman (otomatisasi gudang, mitra logistik lebih cepat) supaya lead time turun ke 4 hari dan OFR ikut naik.</p>"),
        ]))

    # ---------------- COMPO DECK ----------------
    P = soal.AUDIO
    L_.append(L("b-audio", "COMPO dan DECK", "Keluar di EAS 2024 · soal 1, nilai 50 · dua produk akhir",
        "<p>Dua produk akhir berbagi komponen yang sama, dan komponen C punya subkomponen yang juga dipakai langsung oleh produk akhir.</p>",
        [
            kartu_soal("Home industry audio", ["Home industry audio merencanakan produksi 3 bulanan dengan produk andalan <b>COMPO</b> dan <b>DECK</b>. Ramalan permintaan <b>COMPO minggu ke-8 sebanyak 100 unit</b> dan <b>DECK minggu ke-5 sebanyak 150 unit</b>.",
                "Setiap COMPO memerlukan <b>2 E dan 3 C</b>. Setiap DECK memerlukan <b>2 C, 1 D, dan 1 E</b>. Komponen C memerlukan subkomponen <b>2 D dan 1 E</b>. Di awal periode, stok gudang COMPO 15 unit, DECK 5 unit, C 50 unit, D 60 unit, dan E 30 unit.",
                "Kuantitas pesanan COMPO dan DECK <b>LFL</b>, lead time masing-masing <b>2 minggu</b>. Komponen C lead time <b>1 minggu</b>, subkomponen D dan E lead time masing-masing <b>1 minggu</b>. D dan E dibeli dari perusahaan lain dengan harga <b>$4 dan $5 per unit</b>, biaya pesan <b>$50 dan $65</b>, biaya simpan <b>$0,2 per unit per minggu</b>. <b>Pembayaran dilakukan pada saat pesan.</b>"],
                ditanya=["Bantulah manajer produksi menyediakan uang pada setiap akhir minggu."]),
            pohon(P, akar=["CO", "DE"], judul="Struktur produk dua produk akhir", llc={"D": 2, "E": 2}),
            mrp.blok_mrp(P, "Catatan MRP COMPO dan DECK", id_="b-audio"),
            cerita("D dan E punya tiga induk sekaligus (COMPO, DECK, C). Karena itu keduanya diberi kode level 2 dan dihitung paling akhir, setelah <b>semua</b> kebutuhan dari tiga induk terkumpul per minggu."),
            mrp.blok_dana(P, soal.AUDIO_BIAYA, judul="Uang yang disediakan tiap akhir minggu", id_="b-audio-dana"),
            catat("<p class='j'><b>Uang yang disediakan, minggu 1 $2.863, minggu 2 $1.420, minggu 4 $3.430, dan minggu 5 $915</b>, total $8.628.</p>", "Kalimat jawaban"),
        ]))
    L_.append(L("b-uraian24", "PT AMI, PT Maju Sejahtera, PT NRI", "Keluar di EAS 2024 · soal 2 sampai 4, nilai masing-masing 25",
        "<p>Tiga soal uraian tentang prosedur pengadaan, penyimpanan dan distribusi, serta Lean.</p>",
        [
            kartu_soal("PT AMI", ["<b>PT AMI</b> adalah produsen smartphone yang menghadapi masalah pengadaan komponen elektronik (layar LCD, baterai, prosesor). <b>Tidak ada sistem pengadaan terstandar</b>, sering terjadi <b>perbedaan spesifikasi komponen dari supplier dengan kebutuhan produksi</b>, dan tidak ada dokumentasi terstruktur. Perusahaan mempertimbangkan <b>e-procurement</b> tetapi belum memahami langkahnya."],
                ditanya=["Jelaskan prosedur pengadaan ideal yang dapat diterapkan PT AMI untuk memastikan spesifikasi komponen sesuai kebutuhan produksi.", "Jelaskan bagaimana PT AMI dapat mengimplementasikan e-procurement untuk meningkatkan efisiensi pengadaan, sertakan langkah-langkahnya."]),
            kartu("Kerangka jawaban PT AMI", ol([
                "Prosedur pembelian rutin dengan dokumen terstruktur, yaitu PR atau MR berisi spesifikasi teknis lengkap, PO yang memuat spesifikasi dan terms and conditions, monitoring pengiriman, incoming inspection oleh bagian kualitas, lalu pembayaran.",
                "Spesifikasi dijaga lewat data barang dan pemasok yang terpelihara dan sertifikasi pemasok (ISO 9000).",
                "E-procurement diterapkan bertahap, yaitu e-catalogue, seleksi awal pemasok, e-tender atau e-auction, lalu private exchange untuk PO dan pembayaran."]), "catat"),
            kartu_soal("PT Maju Sejahtera", ["<b>PT Maju Sejahtera</b> memproduksi olahan susu (susu cair, yogurt, keju) dengan pabrik di Bandung dan distribusi ke Jakarta, Surabaya, Yogyakarta, Semarang, dan Medan. <b>Gudang bahan baku tidak punya sistem pendingin memadai</b> sehingga susu rusak sebelum diproses. <b>Pengiriman susu cair ke Jakarta dan Surabaya sering terkena kemacetan</b> dan menaikkan biaya operasional."],
                ditanya=["Jelaskan konsep penyimpanan barang yang baik untuk mencegah kerusakan bahan baku di gudang.", "Rancang strategi distribusi yang efisien untuk mengatasi keterlambatan pengiriman ke Semarang dan Medan serta mengurangi dampak kemacetan ke Jakarta dan Surabaya."]),
            kartu("Kerangka jawaban PT Maju Sejahtera", ol([
                "Penyimpanan, gudang berpendingin, FIFO, pemeriksaan kualitas saat penerimaan, pemantauan suhu dengan IoT, dan JIT supaya susu mentah tidak lama disimpan.",
                "Distribusi, gudang regional atau cross-dock dekat Semarang dan Medan, pengiriman ke Jakarta dan Surabaya di luar jam sibuk dengan rute TMS dan GPS, armada berpendingin."]), "catat"),
            kartu_soal("PT NRI", ["<b>PT NRI</b> memproduksi beton pracetak dan mendapat kontrak memasok elemen struktur jembatan di Lombok. <b>Kapasitas produksi tidak mampu memenuhi permintaan mendadak</b> sehingga pengiriman tertunda sampai 20%. <b>Pemasok bahan baku utama mengalami masalah stok</b> sehingga pasokan berkurang sampai 30%. <b>15% elemen struktur gagal uji inspeksi lapangan.</b>"],
                ditanya=["Identifikasi akar penyebab ketiga tantangan dan dampaknya terhadap proyek.", "Berikan rekomendasi strategi dengan pendekatan Lean Supply Chain dan jelaskan bagaimana strategi itu meningkatkan kinerja rantai pasok."]),
            kartu("Kerangka jawaban PT NRI", ol([
                "Akar masalah, kapasitas produksi tidak fleksibel, ketergantungan pada satu pemasok, dan pengendalian kualitas lemah.",
                "Lean supply chain, produksi terjadwal rata (level schedule), tambah pemasok cadangan dan kemitraan, quality at source dengan inspeksi di tiap tahap.",
                "Dampaknya ke KPI, on-time delivery naik, tingkat cacat (DPMO) turun, dan lead time lebih pendek."]), "catat"),
        ]))

    # ---------------- Produk Z tanpa V berisi U + OEM ----------------
    P = soal.Z21
    oem = H["oem"]
    L_.append(L("b-z21", "Produk Z dan benchmark OEM", "Keluar di EAS 2021 · kasus A (MRP) dan kasus B (kinerja)",
        "<p>Kasus A mirip Produk Z di atas, bedanya V tidak berisi U sehingga tidak ada pesanan terlambat. Kasus B meminta benchmark kinerja selama 52 minggu.</p>",
        [
            soal_z("", ["Buat struktur produk.", "Buat Bill of Material-nya.", "Buat jadwal produksi subkomponen U, V, dan W.",
                    "Jika komponen U, V, W dibeli dari perusahaan lain dengan harga $4, $7, $5 per unit, biaya pesan $45, $50, $65, dan biaya simpan $0,2 per unit per bulan, tentukan berapa dana yang harus disediakan dan kapan waktunya."]),
            mrp.blok_mrp(P, "Kasus A, catatan MRP produk Z", id_="b-z21"),
            mrp.blok_dana(P, soal.Z_BIAYA, judul="Kasus A butir d. Dana untuk U, V, W", id_="b-z21-dana"),
            kartu_soal("Perusahaan sepeda motor (OEM) dan benchmark", ["Perusahaan sepeda motor ingin mengukur kinerja rantai pasok dan melakukan benchmark dengan perusahaan sejenis. Analisis dilakukan selama <b>1 tahun (52 minggu)</b>."],
                tabel=[("", ["Deskripsi", "OEM", "Benchmark"], [["Pendapatan bersih", "$1.000.000", "$1.200.000"], ["Biaya penjualan", "$720.000", "$935.000"], ["Persediaan bahan mentah", "$14.000", "$16.000"], ["Persediaan barang setengah jadi", "$20.000", "$25.000"], ["Persediaan barang jadi", "$11.000", "$14.000"], ["Jumlah aset", "$350.000", "$600.000"]])],
                ditanya=["Jelaskan tujuan pengukuran kinerja rantai pasok.", "Apa saja proses utama supply chain menurut SCOR? Jelaskan.", "Apakah perusahaan benchmark lebih baik dibanding OEM?"]),
            tabel(["Ukuran", "Rumus", "OEM", "Benchmark"], [
                ["Total persediaan", "bahan + setengah jadi + barang jadi", "$45.000", "$55.000"],
                ["Persentase aset di persediaan", "persediaan ÷ total aset", pct(oem["oem"]["pct_aset"], 2), pct(oem["ben"]["pct_aset"], 2)],
                ["Inventory turnover", "biaya penjualan ÷ persediaan", rb(oem["oem"]["ito"]), rb(oem["ben"]["ito"])],
                ["Weeks of supply", "persediaan ÷ (biaya penjualan ÷ 52)", rb(round(oem["oem"]["wos"], 2)) + " minggu", rb(round(oem["ben"]["wos"], 2)) + " minggu"]],
                judul="Jawaban butir 3", kiri=[1]),
            catat("<p class='j'><b>Perusahaan benchmark lebih baik</b>. Persediaannya hanya 9,17% dari aset (OEM 12,86%), berputar 17 kali setahun (OEM 16 kali), dan cukup untuk 3,06 minggu (OEM 3,25 minggu). OEM perlu menurunkan persediaan, terutama barang setengah jadi.</p>"),
            catat(ul(["Butir 1, tujuan pengukuran adalah efisiensi operasional, kualitas produk atau layanan, responsivitas, ketahanan dan fleksibilitas, serta keberlanjutan.",
                      "Butir 2, lima proses SCOR adalah Plan (merencanakan permintaan dan persediaan), Source (membeli bahan), Make (produksi), Deliver (menyimpan dan mengirim), dan Return (menangani pengembalian)."]), "Jawaban butir 1 dan 2"),
        ]))

    # ---------------- Meja kursi tamu ----------------
    P = soal.MEUBEL
    L_.append(L("b-meubel", "Set meja kursi tamu", "Keluar di Tes II 2023/2024 · ada persediaan pengaman dan dua ukuran lot",
        "<p>Soal MRP dengan sebelas barang, tiga persediaan pengaman, dan tiga ukuran lot berbeda. Yang ditanya kayu, barang di level paling bawah dengan empat induk.</p>",
        [
            kartu_soal("Set meja kursi tamu", ["Satu set meja kursi tamu terdiri dari <b>1 meja dan 4 kursi</b>. Meja = <b>alas A (1) + kaki (4)</b>. Alas A = <b>kayu (2) + kaca (1)</b>. Kursi = <b>alas B (1) + kaki (4) + sandaran (1)</b>. Alas B = <b>kayu (2) + kain (2)</b>. Kaki = <b>kayu (1)</b>. Sandaran = <b>kain (1) + busa (1)</b>.",
                "Permintaan <b>100 set di minggu 7</b> dan <b>150 set di minggu 12</b>. Harga kayu <b>$5 per unit</b>, dibayar saat pesan."],
                tabel=[("", ["", "Set", "Meja", "Kursi", "Alas A", "Alas B", "Kaki", "Sandaran", "Kayu", "Kaca", "Kain", "Busa"], [
                    ["Persediaan", "–", 20, 30, "–", 20, "–", 25, "–", "–", "–", 30], ["Persediaan pengaman", "–", "–", "–", "–", 15, "–", 15, "–", "–", "–", 25],
                    ["Waktu tunggu", 1, 2, 1, 1, 2, 2, 1, 1, 3, 2, 1], ["Ukuran lot", "LFL", "LFL", "LFL", 50, "LFL", 100, "LFL", 100, "LFL", "LFL", "LFL"]])],
                ditanya=["Susun jadwal pemesanan kayu.", "Tentukan uang yang disediakan untuk kayu tiap minggu."]),
            pohon(P, judul="Struktur produk", llc={"KY": 3, "KA": 2}),
            mrp.blok_mrp(P, "Catatan MRP lengkap", id_="b-meubel"),
            mrp.blok_dana(P, {"KY": dict(harga=5)}, judul="Uang untuk kayu, bayar saat pesan", id_="b-meubel-dana"),
            catat("<p class='j'><b>Kayu dipesan 400 di minggu 1, 2.400 di minggu 2, 600 di minggu 6, dan 3.900 di minggu 7. Uang yang disediakan $2.000, $12.000, $3.000, dan $19.500.</b></p>", "Kalimat jawaban"),
            jebak(["Kebutuhan neto kayu minggu 3 sebesar 2.330, tetapi lot kelipatan 100 membuat yang dipesan 2.400 (dilepas minggu 2), jadi uangnya 2.400 × $5 = $12.000, bukan 2.330 × $5.",
                   "Kaca dibutuhkan 100 di minggu 3 dengan waktu tunggu 3 minggu, jadi pesanannya terlambat."]),
        ]))
    return dict(judul="Bonus · Soal tahun sebelumnya", nomor="B", langkah=L_)
