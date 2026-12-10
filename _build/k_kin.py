from k_umum import *
from k_umum import kartu_soal


def babak():
    L_ = []
    L_.append(L("k-kenapa", "Kenapa kinerja rantai pasok diukur", "CPMK8 · pengukuran kinerja rantai pasok",
        f"<p>Rantai pasok sudah berjalan, dari MRP sampai distribusi. Pertanyaan terakhirnya, {mark('apakah semua itu bekerja efektif dan efisien')}? Pengukuran kinerja menjawabnya dengan angka, lalu menunjukkan bagian mana yang harus diperbaiki.</p>",
        [
            tabel(["Tujuan", "Yang dinilai"], [["Efisiensi operasional", "Seberapa baik sumber daya dipakai"], ["Kualitas produk atau layanan", "Kemampuan memberi produk berkualitas"], ["Responsivitas", "Kecepatan memenuhi permintaan"],
                                                ["Ketahanan dan fleksibilitas", "Kemampuan beradaptasi dan pulih dari gangguan"], ["Keberlanjutan", "Mengurangi dampak lingkungan"]], judul="Lima tujuan pengukuran", kiri=[1]),
            tabel(["Dimensi", "Yang diukur", "KPI contoh"], [
                ["Reliabilitas", "Akurasi pemenuhan pesanan, kualitas, konsistensi pengiriman", "Order Fulfillment Rate, Perfect Order Rate"],
                ["Responsivitas", "Kecepatan merespons pesanan", "Lead Time, On-Time Delivery"],
                ["Agilitas", "Fleksibilitas menghadapi perubahan permintaan", "Flexibility Rate, Upside Supply Chain Flexibility"],
                ["Biaya", "Biaya total seluruh aktivitas", "Total Supply Chain Cost, Cost per Order"],
                ["Aset", "Efisiensi pemakaian aset dan modal", "Inventory Turnover, Days of Inventory"],
            ], judul="Lima dimensi kinerja dan KPI-nya", kiri=[1, 2]),
            cerita("Lima dimensi ini berasal dari SCOR. Cara mudah mengingatnya, <b>tiga dimensi menghadap pelanggan (reliabilitas, responsivitas, agilitas) dan dua menghadap ke dalam (biaya dan aset)</b>. Soal hitungan biasanya meminta satu KPI dari tiap dimensi, lalu membandingkannya dengan target atau pesaing."),
            catat("<p class='j'><b>Pengukuran kinerja rantai pasok bertujuan memastikan setiap bagian rantai pasok bekerja efektif dan efisien</b>, mengidentifikasi area yang perlu diperbaiki, dan meningkatkan keunggulan kompetitif, dengan menilai efisiensi, kualitas, responsivitas, ketahanan, dan keberlanjutan.</p>", "Kalimat siap tulis"),
        ]))

    L_.append(L("k-metode", "Metode pengukuran, BSC sampai Lean", "Balanced Scorecard, SCOR, KPI, Six Sigma, Lean",
        f"<p>Ada beberapa kerangka untuk menyusun pengukuran. {mark('SCOR paling sering ditanya di ujian')}, terutama lima proses utamanya.</p>",
        [
            tabel(["Metode", "Inti", "Contoh di rantai pasok"], [
                ["Balanced Scorecard (BSC)", "Empat perspektif, yaitu keuangan, pelanggan, proses bisnis internal, pembelajaran dan pertumbuhan", "Biaya inventori, kepuasan pelanggan, lead time, pelatihan karyawan"],
                ["SCOR", "Lima proses, yaitu Plan, Source, Make, Deliver, Return", "Waktu pesanan sampai kirim diukur di Deliver, biaya bahan di Source"],
                ["KPI", "Indikator spesifik yang dianggap penting", "Target OFR 95%, aktual 90%"],
                ["Six Sigma", "Mengurangi variabilitas dan cacat, target 3,4 DPMO, siklus DMAIC", "DPMO, cycle time, kualitas pemasok, on-time delivery"],
                ["Lean", "Menghapus pemborosan (waste)", "Inventory turnover, lead time reduction, tujuh pemborosan"],
            ], judul="Lima metode", kiri=[1, 2]),
            tabel(["Proses SCOR", "Isinya"], [["Plan", "Peramalan, perencanaan inventori, manajemen permintaan"], ["Source", "Pengadaan bahan baku atau produk"], ["Make", "Produksi dan transformasi bahan"], ["Deliver", "Penyimpanan, distribusi, pengiriman ke pelanggan"], ["Return", "Penanganan produk yang dikembalikan"]], judul="Lima proses utama SCOR", kiri=[1]),
            cerita("SCOR dikembangkan Supply Chain Council (sekarang dikelola ASCM sebagai SCOR Digital Standard) dan mengukur <b>kecepatan, kualitas, biaya, dan fleksibilitas</b> di tiap proses. Kalau soal memberi kasus pengiriman yang terlambat karena gudang lambat, masalahnya ada di proses <b>Deliver</b>, dan KPI yang dipakai adalah on-time delivery, order fulfillment, dan lead time pemrosesan gudang."),
            catat(ul(["Plan, merencanakan permintaan dan persediaan.", "Source, membeli bahan dari pemasok.", "Make, mengubah bahan menjadi produk.", "Deliver, menyimpan dan mengirim ke pelanggan.", "Return, menangani produk yang dikembalikan."]), "Kerangka jawaban proses SCOR"),
        ]))

    L_.append(L("k-langkah", "Langkah mengukur dan memilih KPI", "Struktur pengukuran dan penentuan indikator",
        f"<p>Indikator kinerja adalah metrik spesifik untuk menilai efektivitas dan efisiensi operasi. {mark('KPI yang baik lahir dari tujuan, bukan dari data yang kebetulan ada')}.</p>",
        [
            tabel(["Langkah pengukuran kinerja", "Langkah menentukan indikator"], [
                ["1. Menentukan tujuan dan sasaran", "1. Menetapkan tujuan strategis rantai pasok"], ["2. Memilih KPI yang tepat", "2. Mengidentifikasi proses utama"],
                ["3. Mengumpulkan data", "3. Mengidentifikasi dimensi pengukuran utama"], ["4. Menganalisis data", "4. Menggali sumber data"], ["5. Pelaporan dan tindak lanjut", "5. Menerapkan kerangka pengukuran yang relevan"]],
                judul="Dua urutan langkah", kiri=[0, 1]),
            tabel(["Faktor pemilihan KPI", "Artinya"], [["Relevansi", "Sesuai tujuan strategis"], ["Keterukuran", "Datanya mudah didapat dan andal"], ["Waktu", "Bisa diukur per periode untuk melihat tren"], ["Keputusan", "Mendukung pengambilan keputusan"], ["Komunikasi", "Mudah dimengerti semua pihak"]], judul="Faktor pemilihan KPI", kiri=[1]),
            tabel(["Bidang", "KPI"], [["Logistik", "Efisiensi waktu pengiriman, biaya transportasi dan penyimpanan, rasio pemenuhan pesanan, tingkat pemakaian inventori"], ["Penyimpanan", "Inventory turnover, stock-out rate, holding cost, lead time adherence"]], judul="KPI logistik dan penyimpanan", kiri=[1]),
            cerita("Analisis data berarti membandingkan KPI dengan <b>target</b> atau <b>benchmark industri</b>, lalu mencari akar masalahnya (root cause analysis). Setelah perbaikan dilakukan, KPI diukur lagi untuk melihat apakah tindakannya efektif."),
        ]))

    sa = H["slideA"]
    L_.append(L("k-contoh", "Contoh kasus Perusahaan A", "Kasus Perusahaan A, distributor elektronik",
        f"<p>Ini bentuk soal hitungan kinerja yang paling sering keluar. {mark('Tiga KPI dihitung, dibandingkan dengan target, lalu ditafsirkan')}.</p>",
        [
            kartu_soal("Perusahaan A, distributor elektronik", ["Perusahaan A adalah distributor barang elektronik yang menjual produk lewat toko ritel dan online. Perusahaan ingin mengukur kinerja rantai pasoknya dalam <b>satu kuartal terakhir</b> untuk meningkatkan efisiensi dan kualitas layanan. Data yang diperoleh sebagai berikut."],
                tabel=[("", ["Data", "Nilai"], [["Lead time dari pesanan diterima sampai pengiriman", "<b>5 hari</b>"], ["Target lead time rata-rata", "<b>3 hari</b>"], ["Total penjualan selama kuartal", "<b>$1.500.000</b>"], ["Nilai rata-rata inventori selama kuartal", "<b>$500.000</b>"], ["Total pesanan yang diterima", "<b>1.200</b>"], ["Total pesanan yang dipenuhi tepat waktu", "<b>1.080</b>"]])],
                ditanya=["Bandingkan lead time aktual dengan target dan tafsirkan.", "Hitung inventory turnover dan tafsirkan.", "Hitung order fulfillment rate dan bandingkan dengan target 95%.", "Susun rencana perbaikan."]),
                        rumus(r"\text{Inventory Turnover} = \frac{\text{Total penjualan}}{\text{Rata-rata nilai inventori}} = \frac{1.500.000}{500.000} = 3 \tag{8.1}", "Inventory turnover"),
            rumus(r"\text{OFR} = \frac{\text{Pesanan dipenuhi tepat waktu}}{\text{Total pesanan}} \times 100\% = \frac{1.080}{1.200} \times 100\% = 90\% \tag{8.2}", "Order fulfillment rate"),
            tabel(["KPI", "Aktual", "Target", "Tafsiran"], [["Lead time", "5 hari", "3 hari", "Lebih lambat 2 hari, proses pesanan dan pengiriman perlu dipercepat"], ["Inventory turnover", "3 kali per kuartal", "4 sampai 5 kali", "Persediaan berputar lambat, stok mungkin terlalu tinggi"], ["Order fulfillment rate", "90%", "95%", "Masih di bawah target, keterlambatan perlu dicari penyebabnya"]], judul="Ringkasan analisis", kiri=[3]),
            catat("<p class='j'><b>Inventory turnover sebesar 3 berarti rata-rata persediaan terjual habis dan diganti 3 kali dalam satu kuartal.</b> <b>Order fulfillment rate 90% berarti 90% pesanan dipenuhi tepat waktu</b>, masih di bawah target 95%.</p>", "Kalimat tafsiran"),
            jebak(["Ada dua versi rumus, <b>HPP ÷ rata-rata persediaan</b> atau total penjualan ÷ rata-rata persediaan. Pakai yang datanya diberikan soal. Kalau ada HPP, pakai HPP.",
                   "Kalau soal memberi persediaan awal dan akhir, rata-ratanya (awal + akhir)/2 dihitung dulu."]),
            latihan([("Sebuah toko punya penjualan Rp2.400.000.000 dan rata-rata inventori Rp600.000.000. Berapa inventory turnover?", 4, 0.01, "2.400.000.000 / 600.000.000 = 4 kali per kuartal.", "kali")]),
        ]))

    ln = H["lean"]
    akt = ["Penerimaan pesanan", "Verifikasi pesanan", "Pengambilan barang (picking)", "Pengemasan (packing)", "Waktu tunggu pengiriman", "Transportasi"]
    rows = [[a, s, d, x] for a, s, d, x in zip(akt, ln["seb"], ln["ses"], ln["selisih"])] + [["<b>Total lead time</b>", f"<b>{ln['lt_s']}</b>", f"<b>{ln['lt_d']}</b>", f"<b>{ln['lt_s']-ln['lt_d']}</b>"]]
    L_.append(L("k-lean", "Latihan 1, lead time setelah Lean", "Latihan 1 · PT Fast Logistics",
        f"<p>PT Fast Logistics menerapkan Lean untuk membuang aktivitas yang tidak memberi nilai tambah. Karena semua aktivitas berurutan, {mark('lead time adalah jumlah waktu semua aktivitas')}. Target lead time maksimal 26 jam.</p>",
        [
            kartu_soal("PT Fast Logistics", ["PT Fast Logistics menyediakan jasa pergudangan dan distribusi barang. Perusahaan ingin meningkatkan responsivitas rantai pasok dengan menerapkan <b>pendekatan Lean</b> untuk mengurangi aktivitas yang tidak memberi nilai tambah. Berikut rata-rata waktu setiap tahapan pemenuhan pesanan sebelum dan sesudah penerapan Lean.",
                "Perusahaan menetapkan <b>target lead time maksimal 26 jam</b>. <b>Seluruh aktivitas dilakukan secara berurutan.</b>"],
                tabel=[("", ["Aktivitas", "Sebelum (jam)", "Sesudah (jam)"], [["Penerimaan pesanan", 2, 1], ["Verifikasi pesanan", 3, 2], ["Pengambilan barang (picking)", 5, 4], ["Pengemasan (packing)", 4, 3], ["Waktu tunggu pengiriman", 10, 4], ["Transportasi", 12, 10]])],
                ditanya=["Hitung total lead time sebelum dan sesudah penerapan Lean.", "Hitung persentase penurunan lead time setelah penerapan Lean.", "Tentukan aktivitas yang memberikan kontribusi terbesar terhadap pengurangan lead time.", "Apakah perusahaan telah mencapai target kinerja? Berikan interpretasi dan rekomendasi perbaikan."]),
            tabel(["Aktivitas", "Sebelum (jam)", "Sesudah (jam)", "Pengurangan"], rows, judul="Data dan hitungan", kiri=[0], sorot=[4, 6]),
            rumus(r"\%\text{ penurunan} = \frac{LT_{\text{sebelum}} - LT_{\text{sesudah}}}{LT_{\text{sebelum}}} \times 100\% = \frac{36 - 24}{36} \times 100\% = 33{,}3\% \tag{8.3}", "Persentase penurunan"),
            uji("Jawaban per butir", [["a", "Lead time sebelum = 36 jam, sesudah = 24 jam"], ["b", "Penurunan 33,3%"], ["c", "Waktu tunggu pengiriman, berkurang 6 jam (10 jadi 4)"],
                                      ["d", "Target tercapai karena 24 ≤ 26 jam. Lean berhasil memangkas waktu tunggu, perbaikan berikutnya diarahkan ke transportasi yang masih 10 jam, misalnya optimasi rute"]]),
            jebak(["Lead time aktivitas berurutan adalah <b>jumlah</b>, bukan rata-rata.", "Persentase penurunan dibagi nilai <b>sebelum</b>, bukan sesudah."]),
            latihan([("Kalau transportasi sesudah Lean turun lagi jadi 8 jam, berapa lead time sesudahnya?", 22, 0.01, "24 − 2 = 22 jam.", "jam")]),
        ]))

    g = H["gudang"]
    s, m = g["sby"], g["mlg"]
    L_.append(L("k-gudang", "Latihan 2, inventory turnover dan days of inventory", "Latihan 2 · PT Nusantara Retail",
        f"<p>Dua gudang dibandingkan selama satu kuartal (90 hari). {mark('Days of inventory adalah kebalikan inventory turnover dalam satuan hari')}, jadi keduanya selalu bergerak berlawanan.</p>",
        [
            kartu_soal("PT Nusantara Retail", ["PT Nusantara Retail memiliki dua gudang distribusi, yaitu Gudang Surabaya dan Gudang Malang. Manajemen ingin mengetahui gudang yang pengelolaan persediaannya lebih efisien berdasarkan <b>inventory turnover dan days of inventory</b>. Berikut data operasional kedua gudang selama <b>satu kuartal (90 hari)</b>."],
                tabel=[("", ["Keterangan", "Gudang Surabaya", "Gudang Malang"], [["Harga pokok penjualan (HPP)", "Rp900 juta", "Rp1.200 juta"], ["Nilai persediaan awal", "Rp250 juta", "Rp400 juta"], ["Nilai persediaan akhir", "Rp350 juta", "Rp600 juta"], ["Jumlah hari mengalami stock-out", "3 hari", "9 hari"]]),
                       ("Target perusahaan", ["Indikator", "Target"], [["Inventory turnover", "Minimal 3 kali per kuartal"], ["Days of inventory", "Maksimal 30 hari"], ["Stock-out rate", "Maksimal 5%"]])],
                ditanya=["Hitung rata-rata nilai persediaan masing-masing gudang.", "Hitung inventory turnover masing-masing gudang.", "Hitung days of inventory masing-masing gudang.", "Hitung stock-out rate masing-masing gudang.", "Berdasarkan ketiga indikator, tentukan gudang yang kinerjanya lebih baik dan berikan rekomendasi untuk gudang lainnya."]),
            rumus(r"\begin{aligned} \bar I &= \frac{I_{awal} + I_{akhir}}{2} & (8.4) \\ ITO &= \frac{HPP}{\bar I} & (8.5) \\ DOI &= \frac{\text{hari periode}}{ITO} = \frac{\bar I}{HPP} \times \text{hari periode} & (8.6) \\ SOR &= \frac{\text{hari stock-out}}{\text{hari periode}} \times 100\% & (8.7) \end{aligned}", "Empat rumus"),
            tabel(["KPI", "Surabaya", "Malang", "Target", "Lolos"], [
                ["Rata-rata persediaan", f"Rp{rb(s['avg'])} juta", f"Rp{rb(m['avg'])} juta", "", ""], ["Inventory turnover", f"{rb(s['ito'])} kali", f"{rb(m['ito'])} kali", "≥ 3", "Surabaya"],
                ["Days of inventory", f"{rb(s['doi'])} hari", f"{rb(m['doi'])} hari", "≤ 30", "Surabaya"], ["Stock-out rate", pct(s["sor"], 2), pct(m["sor"], 2), "≤ 5%", "Surabaya"]], judul="Hasil"),
            catat("<p class='j'><b>Gudang Surabaya berkinerja lebih baik dan memenuhi ketiga target</b> (ITO 3 kali, DOI 30 hari, stock-out 3,33%). Gudang Malang menyimpan persediaan terlalu lama (37,5 hari) tetapi justru sering kehabisan (10%), tanda komposisi stoknya tidak sesuai permintaan. Rekomendasinya, perbaiki peramalan dan tetapkan reorder point per barang supaya stok yang lambat dikurangi dan barang yang laku tidak kosong.</p>"),
            latihan([("Berapa days of inventory Gudang Malang?", 37.5, 0.05, "ITO 1.200/500 = 2,4. DOI = 90/2,4 = 37,5 hari.", "hari"),
                     ("Berapa stock-out rate Gudang Surabaya (persen, 2 desimal)?", 3.33, 0.01, "3/90 = 3,33%.", "%")]),
        ]))

    pr = H["prima"]
    L_.append(L("k-pesanan", "Latihan 3, on-time delivery dan perfect order", "Latihan 3 · PT Prima Express",
        f"<p>PT Prima Express menerima 2.500 pesanan dalam sebulan. Bedanya dua KPI ini sederhana. {mark('On-time delivery hanya melihat waktu, perfect order melihat waktu dan kebenaran pesanan sekaligus')}.</p>",
        [
            kartu_soal("PT Prima Express", ["PT Prima Express menyediakan jasa logistik pengiriman produk lewat platform e-commerce. Dalam satu bulan perusahaan menerima <b>2.500 pesanan</b> dengan hasil evaluasi seperti tabel. <b>Setiap pesanan hanya masuk satu kategori</b> dan seluruh pesanan sudah dikirim. Pesanan tepat waktu dan tanpa kesalahan dianggap memenuhi seluruh kriteria pesanan sempurna.",
                "Manajemen menetapkan <b>target on-time delivery 97%</b> dan <b>perfect order rate 95%</b>."],
                tabel=[("", ["Kategori pesanan", "Jumlah"], [["Dikirim tepat waktu dan tanpa kesalahan", "2.250"], ["Tepat waktu tetapi produk rusak", 75], ["Tepat waktu tetapi salah produk", 50], ["Terlambat tetapi produk sesuai", 100], ["Terlambat dan salah produk", 25], ["Total pesanan", "2.500"]])],
                ditanya=["Hitung persentase on-time delivery (OTD).", "Hitung persentase perfect order rate (POR).", "Hitung kesenjangan antara kinerja aktual dan target untuk masing-masing indikator dalam poin persentase.", "Jika jumlah pesanan tetap, berapa tambahan pesanan yang harus dikirim tepat waktu dan berapa tambahan pesanan yang harus dipenuhi sempurna agar masing-masing target tercapai?", "Identifikasi permasalahan utama perusahaan dan berikan rekomendasi perbaikan."]),
            tabel(["Kategori", "Jumlah", "Tepat waktu", "Sempurna"], [["Tepat waktu, tanpa kesalahan", "2.250", "✓", "✓"], ["Tepat waktu, produk rusak", 75, "✓", ""], ["Tepat waktu, salah produk", 50, "✓", ""], ["Terlambat, produk sesuai", 100, "", ""], ["Terlambat dan salah produk", 25, "", ""], ["<b>Jumlah</b>", "<b>2.500</b>", "<b>2.375</b>", "<b>2.250</b>"]], judul="Memilah kategori", kiri=[0], sorot=[5]),
            rumus(r"\begin{aligned} OTD &= \frac{2.250 + 75 + 50}{2.500} = \frac{2.375}{2.500} = 95\% & (8.8) \\ POR &= \frac{2.250}{2.500} = 90\% & (8.9) \end{aligned}", "On-time delivery dan perfect order rate"),
            uji("Jawaban per butir", [["a", "OTD = 95%"], ["b", "POR = 90%"], ["c", "Kesenjangan OTD 97% − 95% = 2 poin persentase, POR 95% − 90% = 5 poin persentase"],
                                      ["d", f"OTD butuh 97% × 2.500 = 2.425, tambah <b>{pr['tambah_otd']} pesanan</b>. POR butuh 95% × 2.500 = 2.375, tambah <b>{pr['tambah_por']} pesanan</b>"],
                                      ["e", "Masalah utama ada di kualitas pesanan (rusak dan salah produk 150), selain keterlambatan. Perbaiki pengecekan picking dan packing, lalu percepat pemrosesan untuk 125 pesanan terlambat"]]),
            jebak(["Kesenjangan ditulis dalam <b>poin persentase</b> (97% − 95% = 2 poin), bukan 2,1%.", "Pesanan tepat waktu tetapi rusak tetap dihitung di OTD, tetapi tidak di POR."]),
            latihan([("Berapa tambahan pesanan sempurna yang dibutuhkan supaya POR mencapai 95%?", 125, 0.5, "0,95 × 2.500 = 2.375, dikurangi 2.250 = 125.", "pesanan")]),
        ]))

    d = H["dpmo"]
    jenis = ["Jenis produk", "Jumlah produk", "Pengemasan", "Alamat", "Keterlambatan"]
    L_.append(L("k-dpmo", "Latihan 4, DPMO dan Six Sigma", "Latihan 4 · PT Global Fulfillment",
        f"<p>Six Sigma menghitung cacat per sejuta peluang. Kuncinya ada di penyebut, yaitu {mark('jumlah pesanan dikali jumlah peluang salah per pesanan')}. Di sini tiap pesanan punya 5 peluang salah.</p>",
        [
            kartu_soal("PT Global Fulfillment", ["PT Global Fulfillment mengevaluasi kualitas proses pemenuhan pesanan. <b>Setiap pesanan memiliki lima peluang kesalahan</b>, yaitu jenis produk, jumlah produk, pengemasan, alamat pengiriman, dan waktu pengiriman. Perusahaan lalu menerapkan program perbaikan kualitas. Berikut hasil pengamatan sebelum dan sesudah program.",
                "<b>Satu pesanan dapat mengalami lebih dari satu jenis kesalahan.</b> Perusahaan menetapkan <b>target awal 2.000 DPMO</b>."],
                tabel=[("", ["Jenis kesalahan", "Sebelum", "Sesudah"], [["Kesalahan jenis produk", 45, 20], ["Kesalahan jumlah produk", 30, 15], ["Kesalahan pengemasan", 25, 10], ["Kesalahan alamat pengiriman", 20, 5], ["Keterlambatan pengiriman", 80, 30], ["Jumlah pesanan yang diperiksa", "10.000", "10.000"]])],
                ditanya=["Hitung total jumlah kesalahan sebelum dan sesudah perbaikan.", "Hitung DPMO sebelum dan sesudah perbaikan.", "Hitung persentase penurunan DPMO setelah program perbaikan.", "Apakah perusahaan telah mencapai target internal 2.000 DPMO? Bagaimana jika dibandingkan dengan standar Six Sigma 3,4 DPMO?", "Tentukan jenis kesalahan yang perlu diprioritaskan dalam program perbaikan berikutnya."]),
            tabel(["Jenis kesalahan", "Sebelum", "Sesudah", "Berkurang"], [[a, b, c, x] for a, b, c, x in zip(jenis, d["sb"], d["sd"], d["red"])] + [["<b>Total</b>", f"<b>{d['ds']}</b>", f"<b>{d['dd']}</b>", f"<b>{d['ds']-d['dd']}</b>"]], judul="Data dan total kesalahan", kiri=[0], sorot=[4]),
            rumus(r"\begin{aligned} DPMO &= \frac{\text{jumlah cacat}}{\text{jumlah unit} \times \text{peluang per unit}} \times 10^6 & (8.10) \\ DPMO_{\text{sebelum}} &= \frac{200}{10.000 \times 5} \times 10^6 = 4.000 \\ DPMO_{\text{sesudah}} &= \frac{80}{50.000} \times 10^6 = 1.600 \end{aligned}", "Rumus DPMO"),
            uji("Jawaban per butir", [["a", "Total kesalahan 200 sebelum dan 80 sesudah"], ["b", "DPMO 4.000 sebelum dan 1.600 sesudah"], ["c", "Penurunan (4.000 − 1.600)/4.000 = 60%"],
                                      ["d", "Target 2.000 DPMO tercapai karena 1.600 < 2.000. Dibanding standar Six Sigma 3,4 DPMO masih sangat jauh, jadi perbaikan harus berlanjut"],
                                      ["e", "Prioritas berikutnya <b>keterlambatan pengiriman</b> karena masih menyumbang kesalahan terbanyak (30 dari 80)"]]),
            jebak(["Penyebutnya 10.000 × 5 = 50.000 peluang, bukan 10.000 pesanan.", "Prioritas perbaikan dipilih dari kesalahan yang <b>tersisa paling banyak</b> sesudah perbaikan, bukan yang turun paling banyak."]),
            latihan([("Kalau sesudah perbaikan total kesalahan 40, berapa DPMO-nya?", 800, 0.5, "40 / 50.000 × 1.000.000 = 800.", "")]),
        ]))

    bs, tr = H["bench_slide"], H["trans"]
    L_.append(L("k-bench", "Latihan 5, benchmarking dan dampak finansial", "Kasus Perusahaan A dan B · latihan 5 PT Transindo",
        f"<p>Benchmarking membandingkan kinerja dengan pihak yang lebih baik. Internal benchmarking membandingkan antarbagian perusahaan sendiri, external benchmarking membandingkan dengan pesaing. {mark('Kesenjangan kinerja lalu diterjemahkan menjadi uang')}, supaya prioritas perbaikannya jelas.</p>",
        [
            kartu_soal("Perusahaan A dan Perusahaan B", ["Perusahaan A ingin meningkatkan efisiensi rantai pasoknya dalam kecepatan pemenuhan pesanan dan biaya pengiriman. Perusahaan B dipilih sebagai acuan karena dikenal sangat efisien. Data satu kuartal diberikan di tabel. Perusahaan A memproses rata-rata <b>10.000 pesanan per kuartal</b>.",
                "Setiap tambahan satu hari lead time diperkirakan menghilangkan <b>1% pesanan</b>, dengan nilai rata-rata <b>$50 per pesanan</b>. Biaya kompensasi pelanggan untuk keterlambatan <b>$5 per pesanan</b>."],
                tabel=[("", ["Metrik", "Perusahaan A", "Perusahaan B"], [["Lead time (hari)", 8, 5], ["Order fulfillment rate", "90%", "98%"], ["Cost per order", "$12", "$8"]])],
                ditanya=["Hitung kesenjangan ketiga metrik.", "Hitung dampak finansial tiap kesenjangan dan totalnya.", "Susun rencana perbaikan."]),
            tabel(["Metrik", "Perusahaan A", "Perusahaan B", "Kesenjangan"], [["Lead time", "8 hari", "5 hari", "3 hari lebih lambat"], ["Order fulfillment rate", "90%", "98%", "8 poin persentase"], ["Cost per order", "$12", "$8", "$4 lebih mahal"]], judul="Kesenjangan Perusahaan A terhadap B"),
            rumus(r"\begin{aligned} \text{Lead time} &= 10.000 \times 3 \text{ hari} \times 1\% = 300 \text{ pesanan} \times \$50 = \$15.000 \\ \text{OFR} &= 10.000 \times 8\% = 800 \text{ pesanan} \times \$5 = \$4.000 \\ \text{Cost per order} &= 10.000 \times \$4 = \$40.000 \\ \text{Total} &= \$59.000 \end{aligned}", "Dampak finansial Perusahaan A"),
            kartu_soal("PT Transindo", ["PT Transindo adalah perusahaan distribusi produk elektronik yang ingin meningkatkan daya saingnya. Perusahaan melakukan <b>external benchmarking</b> terhadap PT Logistik Sejahtera yang kinerja rantai pasoknya lebih baik. Data kinerja selama satu kuartal diberikan di tabel.",
                "Informasi tambahan. PT Transindo memproses rata-rata <b>20.000 pesanan per kuartal</b>. Setiap tambahan satu hari lead time menyebabkan potensi kehilangan penjualan <b>0,5% dari jumlah pesanan</b>. Rata-rata nilai penjualan setiap pesanan <b>Rp400.000</b>. Biaya kompensasi atas setiap tambahan pesanan yang tidak terpenuhi tepat waktu dibanding benchmark <b>Rp25.000</b>. Ketiga komponen dampak finansial boleh dijumlahkan tanpa penghitungan ganda."],
                tabel=[("", ["Indikator", "PT Transindo", "PT Logistik Sejahtera"], [["Lead time", "7 hari", "4 hari"], ["Order fulfillment rate", "88%", "96%"], ["Cost per order", "Rp45.000", "Rp32.000"]])],
                ditanya=["Hitung kesenjangan kinerja PT Transindo terhadap perusahaan benchmark untuk ketiga indikator.", "Hitung potensi kehilangan pendapatan akibat kesenjangan lead time.", "Hitung tambahan biaya kompensasi pelanggan akibat kesenjangan order fulfillment rate.", "Hitung tambahan biaya operasional akibat kesenjangan cost per order.", "Hitung total potensi dampak finansial dalam satu kuartal.", "Kalau hanya satu indikator yang bisa diprioritaskan, indikator mana yang dipilih berdasarkan dampak finansial terbesar? Jelaskan."]),
            rumus(r"\begin{aligned} \text{(b) Lead time} &= 3 \times 0{,}5\% \times 20.000 = 300 \text{ pesanan} \times Rp400.000 = Rp120.000.000 \\ \text{(c) OFR} &= 8\% \times 20.000 = 1.600 \text{ pesanan} \times Rp25.000 = Rp40.000.000 \\ \text{(d) Cost per order} &= Rp13.000 \times 20.000 = Rp260.000.000 \\ \text{(e) Total} &= Rp420.000.000 \end{aligned}", "Hitungan PT Transindo"),
            catat("<p class='j'>(a) Kesenjangan lead time 3 hari, OFR 8 poin persentase, cost per order Rp13.000. (f) <b>Prioritas perbaikan adalah cost per order</b> karena dampaknya Rp260 juta atau sekitar 62% dari total dampak Rp420 juta. Caranya dengan efisiensi pemrosesan pesanan dan negosiasi tarif pengiriman.</p>", "Jawaban latihan Transindo"),
            jebak(["Dampak lead time memakai persentase kehilangan <b>per hari</b>, jadi dikali selisih hari dulu (3 × 0,5% = 1,5%).", "Prioritas dipilih dari dampak rupiah terbesar, bukan dari selisih persentase terbesar."]),
            latihan([("Berapa potensi kehilangan pendapatan PT Transindo akibat lead time? (juta rupiah)", 120, 0.5, "300 pesanan × Rp400.000 = Rp120 juta.", "juta"),
                     ("Berapa total dampak finansial Transindo? (juta rupiah)", 420, 0.5, "120 + 40 + 260 = Rp420 juta.", "juta")]),
            rangkum(["Lima dimensi kinerja SCOR adalah <b>reliabilitas, responsivitas, agilitas, biaya, dan aset</b>.",
                     "Lima proses SCOR adalah <b>Plan, Source, Make, Deliver, Return</b>.",
                     "ITO = HPP (atau penjualan) ÷ rata-rata persediaan, DOI = hari periode ÷ ITO.",
                     "OFR dan OTD = pesanan tepat waktu ÷ total, POR = pesanan sempurna ÷ total.",
                     "DPMO = cacat ÷ (unit × peluang) × 10⁶, standar Six Sigma 3,4.",
                     "Benchmarking diakhiri dampak finansial, prioritas perbaikan ke dampak terbesar."], "Rangkuman babak kinerja"),
        ]))
    return dict(judul="CPMK8 · Mengukur kinerja rantai pasok", nomor="4", langkah=L_)
