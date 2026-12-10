import copy
from k_umum import *
import mrp, soal

J = soal.JATI
RJ = mrp.hitung(J)
HJ = RJ["H"]
M = soal.MOTOR
lot = H["lot"]


def babak():
    L_ = []

    # 1.1 ------------------------------------------------------------
    L_.append(L("m-kenapa", "Kenapa ada MRP", "CPMK5 · bahan PPT Rencana Kebutuhan Bahan 2026 dan latihan CV Jati Mandiri",
        f"<p>CV Jati Mandiri menerima pesanan {mark('80 meja belajar di minggu 6 dan 120 meja di minggu 8')}. Manajer produksinya langsung dihadapkan pada pertanyaan yang tidak bisa dijawab dengan ramalan. Berapa kaki meja yang harus disiapkan, berapa baut, dan kapan masing-masing harus dipesan supaya meja selesai tepat waktu?</p>",
        [
            cerita(
                "Di CPMK4 kebutuhan barang diramal karena permintaan pelanggan memang tidak pasti. Kebutuhan kaki meja berbeda. Begitu jumlah meja sudah pasti, jumlah kaki tinggal dikali empat. <b>Permintaan yang bisa dihitung dari permintaan barang lain disebut permintaan dependen</b>, sedangkan permintaan meja dari pelanggan disebut permintaan independen.",
                "<b>Material requirements planning (MRP) adalah cara menghitung permintaan dependen itu</b>, lengkap dengan waktunya. MRP menjawab tiga pertanyaan sekaligus, yaitu barang apa yang dibutuhkan, berapa banyak, dan kapan harus dipesan atau mulai dibuat.",
                "Supaya bisa jalan, MRP butuh tiga bahan. Pertama jadwal induk produksi (JPI), yaitu berapa produk akhir yang harus selesai di minggu berapa. Kedua struktur produk atau BOM, yaitu resep satu produk. Ketiga catatan persediaan tiap barang, yaitu stok di gudang, barang yang sudah dipesan, waktu tunggu, dan aturan ukuran pesanan. <b>Di soal ujian, ketiga bahan ini selalu diberikan dalam bentuk kalimat dan satu tabel data</b>, jadi tugas pertama di kertas adalah memilahnya.",
            ),
            tabel(["Bahan MRP", "Isinya", "Bentuknya di soal Jati Mandiri"], [
                ["Jadwal induk produksi (JPI)", "Produk akhir, jumlah, minggu selesai", "Pesanan 80 meja minggu 6 dan 120 meja minggu 8"],
                ["Struktur produk dan BOM", "Komponen penyusun dan jumlah per induk", "1 meja = 1 daun meja, 4 kaki, 1 laci, dan seterusnya"],
                ["Catatan persediaan", "Persediaan di tangan, penerimaan terjadwal, waktu tunggu, ukuran lot", "Tabel kode barang, waktu tunggu, persediaan, penerimaan terjadwal, ukuran lot"],
            ], judul="Tiga bahan MRP dan letaknya di soal", kiri=[1, 2]),
            tabel(["Permintaan", "Contoh", "Cara mendapat angkanya", "Materi"], [
                ["Independen", "Meja belajar dari pelanggan", "Diramal atau dari pesanan", "CPMK2 dan CPMK4"],
                ["Dependen", "Kaki meja, baut, laci", "Dihitung dari jumlah induknya", "CPMK5 (MRP)"],
            ], judul="Dua jenis permintaan"),
            alur([
                ("1. Struktur produk", "Gambar resepnya, tentukan level tiap barang.", "Membawa jumlah per induk dan kode level"),
                ("2. Rencana bruto", "Kapan tiap barang dibutuhkan dan dipesan, gudang dianggap kosong.", "Membawa pola waktu"),
                ("3. Rencana neto", "Kurangi persediaan dan penerimaan terjadwal, terapkan ukuran lot.", "Membawa jadwal pesanan"),
                ("4. Biaya dan dana", "Hitung uang yang disiapkan tiap minggu.", "Jawaban soal dana"),
            ]),
            rangkum([
                "MRP dipakai untuk <b>permintaan dependen</b>, yaitu komponen yang jumlahnya ikut produk akhir.",
                "Tiga pertanyaan MRP adalah <b>apa, berapa, dan kapan</b>.",
                "Tiga bahan MRP adalah <b>JPI, struktur produk atau BOM, dan catatan persediaan</b>.",
                "Urutan kerja di soal selalu struktur produk, rencana bruto, rencana neto, lalu biaya.",
            ]),
        ]))

    # 1.2 ------------------------------------------------------------
    L_.append(L("m-struktur", "Struktur produk dan BOM", "Contoh 1 slide, PT Motor Maju",
        f"<p>Sebelum menghitung apa pun, resep produknya harus kelihatan utuh. {mark('Struktur produk adalah gambar resep itu')}, dan angka di dalam kurung menunjukkan jumlah per satu unit induk langsung, bukan per produk akhir.</p>",
        [
            cerita(
                "PT Motor Maju menerima pesanan 50 sepeda motor. Satu motor (A) butuh 2 roda (B), 1 rangka (C), dan 1 mesin (D). Satu roda butuh 1 velg (E) dan 1 ban (F). Baut (G) dibutuhkan 8 buah per rangka dan 4 buah per mesin.",
                "Gambar dimulai dari produk akhir di puncak, yaitu <b>level 0</b>. Barang yang langsung menyusunnya ada di level 1, penyusun barang level 1 ada di level 2, dan seterusnya. <b>Barang yang muncul di dua tempat (baut) digambar di dua tempat juga</b> karena dua induknya memakai jumlah yang berbeda.",
            ),
            pohon(M, judul="Struktur produk sepeda motor", cat="Kotak kuning menandai barang yang punya lebih dari satu induk. Huruf L menunjukkan level tempat kotak itu berada."),
            tabel(["Level", "Kode", "Barang", "Induk", "Jumlah per induk", "Sumber"], [
                [0, "A", "Sepeda motor", "–", "–", "Dirakit"], [1, "B", "Roda", "A", 2, "Dirakit"], [1, "C", "Rangka", "A", 1, "Dibeli"],
                [1, "D", "Mesin", "A", 1, "Dibeli"], [2, "E", "Velg", "B", 1, "Dibeli"], [2, "F", "Ban", "B", 1, "Dibeli"],
                [2, "G", "Baut", "C", 8, "Dibeli"], [2, "G", "Baut", "D", 4, "Dibeli"],
            ], judul="BOM bertingkat (indented BOM) untuk 1 sepeda motor"),
            cerita("<b>BOM adalah versi tabel dari struktur produk.</b> Kolom sumber nanti menentukan biaya di MRP II, yaitu barang dirakit kena biaya perakitan dan barang dibeli kena biaya pesan. Komponen dengan dua induk ditulis dua baris lalu dijumlahkan saat menghitung."),
            catat(ul(["Gambar pohon dengan produk akhir di atas, tulis kode, nama, dan angka dalam kurung di tiap kotak.",
                      "Tulis label <b>Level 0, Level 1, Level 2</b> di sisi kiri gambar.",
                      "Kalau soal minta BOM, salin pohonnya jadi tabel Level, Kode, Barang, Induk, Jumlah per induk."])),
            jebak(["Angka dalam kurung adalah <b>jumlah per induk langsung</b>. Velg 1 per roda, jadi per motor velgnya 2.",
                   "Soal yang menulis \"setiap kaki dipasang dengan 4 baut\" artinya baut ada di bawah kaki, bukan di bawah meja."]),
        ]))

    # 1.3 ------------------------------------------------------------
    llc = {"S": 3}
    L_.append(L("m-llc", "Level dan low-level coding", "Latihan CV Jati Mandiri soal 1",
        f"<p>Baut di Jati Mandiri dipakai di kaki meja (level 2) dan di pegangan laci (level 3). Kalau baut dihitung dua kali di dua level, kebutuhannya terpecah dan persediaannya bisa terpakai dua kali. {mark('Low-level coding memberi satu kode level untuk tiap barang, yaitu level paling bawah tempat barang itu muncul')}.</p>",
        [
            cerita(
                "Soal Jati Mandiri memberi resep berikut. Satu meja belajar (M) terdiri dari 1 daun meja (T), 4 kaki meja (K), dan 1 laci (L). Satu laci terdiri dari 1 badan laci (B) dan 1 pegangan laci (P). Setiap kaki dipasang dengan 4 baut (S), dan setiap pegangan dipasang dengan 2 baut.",
                "Baut muncul di level 2 (di bawah kaki) dan di level 3 (di bawah pegangan). Kodenya diambil yang paling bawah, yaitu <b>level 3</b>. Akibatnya baut dihitung paling akhir, setelah kaki meja dan pegangan laci selesai dihitung sehingga <b>semua kebutuhan baut dari dua induk sudah terkumpul sebelum persediaannya dipakai</b>.",
            ),
            pohon(J, judul="Struktur produk meja belajar", llc=llc, cat="Baut tampil di level 2 dan level 3. Kode levelnya 3, sesuai kunci dosen."),
            tabel(["Kode level", "Barang", "Alasan"], [
                [0, "M · Meja belajar", "Produk akhir"], [1, "T · Daun meja, K · Kaki meja, L · Laci", "Langsung di bawah meja"],
                [2, "B · Badan laci, P · Pegangan laci", "Di bawah laci"], [3, "S · Baut", "Muncul di level 2 dan 3, diambil yang terbawah"],
            ], judul="Kode level tiap barang", kiri=[1, 2]),
            catat(f"<p class='j'>Kalimat jawaban soal 1. <b>Baut muncul di level 2 (komponen kaki meja) dan level 3 (komponen pegangan laci) sehingga kode levelnya 3 dan dihitung paling akhir.</b></p>"),
            rangkum(["Kode level = level <b>paling bawah</b> tempat barang muncul.",
                     "Urutan menghitung catatan MRP mengikuti kode level, dari 0 ke bawah.",
                     "Barang berkode level sama boleh dihitung dalam urutan apa saja."]),
        ]))

    # 1.4 ------------------------------------------------------------
    rows = [["T · Daun meja", "1 × 200", 200], ["K · Kaki meja", "4 × 200", 800], ["L · Laci", "1 × 200", 200],
            ["B · Badan laci", "1 × 200 laci", 200], ["P · Pegangan laci", "1 × 200 laci", 200], ["S · Baut", "4 × 800 + 2 × 200", "<b>3.600</b>"]]
    L_.append(L("m-jumlah", "Menghitung jumlah komponen", "Latihan CV Jati Mandiri soal 2",
        f"<p>Sebelum memasukkan waktu, ada pertanyaan yang lebih sederhana. Untuk seluruh pesanan, berapa banyak tiap komponen? {mark('Hitungannya turun level demi level')} karena tiap komponen dikalikan dengan kebutuhan induk langsungnya.</p>",
        [
            rumus(r"\text{Kebutuhan komponen} = \text{jumlah per induk} \times \text{kebutuhan induk} \tag{5.1}", "Rumus kebutuhan komponen",
                  [[r"\text{jumlah per induk}", "angka dalam kurung di struktur produk"], [r"\text{kebutuhan induk}", "kebutuhan barang satu level di atasnya"]]),
            cerita("Total pesanan 80 + 120 = <b>200 meja</b>. Kaki meja 4 × 200 = 800. Baut punya dua induk, jadi dihitung dari keduanya lalu dijumlahkan, yaitu 4 baut × 800 kaki ditambah 2 baut × 200 pegangan."),
            rumus(r"\begin{aligned} S &= 4 \times 800 + 2 \times 200 \\ &= 3.200 + 400 = 3.600 \text{ baut} \end{aligned}"),
            tabel(["Komponen", "Perhitungan", "Jumlah"], rows, judul="Kunci soal 2, tanpa memperhatikan waktu dan persediaan", sorot=[5]),
            jebak(["Baut dari kaki dihitung dari <b>jumlah kaki (800)</b>, bukan dari jumlah meja. Menulis 4 × 200 = 800 baut adalah kesalahan paling sering.",
                   "Soal ini sengaja mengabaikan persediaan. Persediaan baru dipakai di rencana neto."]),
            latihan([("PT Motor Maju menerima 50 motor. Berapa total baut yang dibutuhkan (8 per rangka, 4 per mesin)?", 600, 0.5,
                      "Rangka 50 dan mesin 50, jadi 8 × 50 + 4 × 50 = 600 baut.", "buah"),
                     ("Kalau pesanan Jati Mandiri hanya 80 meja, berapa baut yang dibutuhkan?", 1440, 0.5,
                      "Kaki 4 × 80 = 320, pegangan 80. Baut 4 × 320 + 2 × 80 = 1.440.", "buah")]),
        ]))

    # 1.5 ------------------------------------------------------------
    bj = mrp.blok_mrp(J, "Rencana kebutuhan bruto Jati Mandiri (soal 3)", bruto=True, id_="jati-bruto")
    L_.append(L("m-bruto", "Waktu tunggu dan rencana bruto", "Latihan CV Jati Mandiri soal 3",
        f"<p>Jumlah sudah ketemu, tetapi pemasok tidak bisa dikirimi \"3.600 baut, kapan saja\". Tiap barang butuh waktu untuk dibuat atau dikirim. {mark('Rencana bruto menelusuri waktu itu mundur dari minggu pesanan')}, dengan anggapan gudang kosong.</p>",
        [
            cerita("<b>Waktu tunggu (lead time)</b> barang yang dibuat sendiri adalah lama pemindahan, penyetelan, dan perakitan. Untuk barang yang dibeli, waktu tunggunya adalah jarak antara pesanan dikirim dan barang tersedia.",
                   "Tiap barang punya dua baris. Baris <b>tanggal dibutuhkan</b> menunjukkan minggu barang harus ada. Baris <b>tanggal pengiriman pesanan</b> menunjukkan minggu pesanannya dilepas, yaitu tanggal dibutuhkan digeser mundur sejauh waktu tunggu.",
                   "Kuncinya ada di cara menurunkan kebutuhan ke komponen. <b>Komponen dibutuhkan saat induknya mulai dikerjakan</b>, yaitu di minggu pengiriman pesanan induk. Kaki meja dibutuhkan di minggu 5 karena meja untuk minggu 6 mulai dirakit di minggu 5."),
            rumus(r"\text{Pengiriman pesanan}(t - LT) = \text{Tanggal dibutuhkan}(t) \tag{5.2}", "Rumus pergeseran waktu tunggu",
                  [["t", "minggu barang dibutuhkan"], ["LT", "waktu tunggu barang itu"]]),
            bj,
            tabel(["Barang", "Waktu tunggu", "Dibutuhkan", "Pesan dilepas"], [
                ["M · Meja", 1, "80 (mg 6), 120 (mg 8)", "mg 5, mg 7"], ["T · Daun meja", 2, "80 (mg 5), 120 (mg 7)", "mg 3, mg 5"],
                ["K · Kaki meja", 1, "320 (mg 5), 480 (mg 7)", "mg 4, mg 6"], ["L · Laci", 1, "80 (mg 5), 120 (mg 7)", "mg 4, mg 6"],
                ["B · Badan laci", 2, "80 (mg 4), 120 (mg 6)", "mg 2, mg 4"], ["P · Pegangan laci", 1, "80 (mg 4), 120 (mg 6)", "mg 3, mg 5"],
                ["S · Baut", 1, "160 (mg 3), 1.280 (mg 4), 240 (mg 5), 1.920 (mg 6)", "mg 2, 3, 4, 5"],
            ], judul="Ringkasan kunci soal 3", kiri=[2]),
            jebak(["Kebutuhan komponen diambil dari baris <b>pengiriman pesanan induk</b>, bukan dari baris dibutuhkan induk.",
                   "Baut punya empat kebutuhan karena dua induknya (kaki dan pegangan) masing-masing punya dua pesanan."]),
            latihan([("Di rencana bruto, berapa baut yang dibutuhkan di minggu 4?", 1280, 0.5, "Kaki dipesan 320 di minggu 4, jadi 4 × 320 = 1.280 baut.", "buah"),
                     ("Di minggu berapa pesanan badan laci pertama dilepas?", 2, 0.1, "Badan laci dibutuhkan minggu 4 (pengiriman laci), waktu tunggu 2, jadi dilepas minggu 2.", "minggu")]),
        ]))

    # 1.6 ------------------------------------------------------------
    bm = mrp.blok_mrp(M, "Catatan MRP PT Motor Maju (Contoh 3 slide)", id_="motor-neto")
    L_.append(L("m-baris", "Enam baris catatan MRP", "Contoh 3 slide, PT Motor Maju",
        f"<p>Rencana bruto menganggap gudang kosong. Padahal PT Motor Maju masih punya 10 motor jadi, 20 roda, dan 100 baut. {mark('Rencana neto memasukkan persediaan itu')}, dan hasilnya merambat ke semua komponen di bawahnya.</p>",
        [
            tabel(["Baris", "Simbol", "Artinya"], [
                ["Kebutuhan bruto", "GR", "Kebutuhan total di minggu itu, dari JPI atau dari induk"],
                ["Penerimaan terjadwal", "SR", "Pesanan lama yang sudah dilepas dan pasti tiba di minggu itu"],
                ["Persediaan di tangan", "OH", "Sisa di gudang pada <b>akhir</b> minggu"],
                ["Kebutuhan neto", "NR", "Kekurangan yang harus ditutup pesanan baru"],
                ["Penerimaan pesanan terencana", "POR", "Jumlah yang diterima, setelah aturan ukuran lot"],
                ["Pengiriman pesanan terencana", "POL", "Minggu pesanan dilepas, yaitu POR digeser mundur sejauh LT"],
            ], judul="Urutan baris sesuai kunci dosen 2026", kiri=[2]),
            rumus(r"\begin{aligned} NR(t) &= \max\left(0,\; GR(t) + SS - OH(t-1) - SR(t)\right) & (5.3) \\ OH(t) &= OH(t-1) + SR(t) + POR(t) - GR(t) & (5.4) \\ POL(t - LT) &= POR(t) & (5.5) \\ GR_{\text{komponen}}(t) &= \textstyle\sum \text{jumlah per induk} \times POL_{\text{induk}}(t) & (5.6) \end{aligned}", "Empat rumus catatan MRP",
                  [["OH(t-1)", "persediaan akhir minggu sebelumnya, minggu 0 = persediaan awal"], ["SS", "persediaan pengaman, nol kalau soal tidak menyebut"],
                   ["POR(t)", "sama dengan NR(t) kalau LFL, atau kelipatan lot terkecil yang menutup NR(t)"]]),
            cerita("Cara memakai tabel di bawah. Tekan <b>Maju</b> berkali-kali dan perhatikan sel kuning. Bingkai hijau menunjukkan sel yang dipakai untuk menghitungnya. Tombol nama barang melompat ke barang itu, dan <b>Selesaikan barang ini</b> mengisi sisa barang yang sedang dikerjakan."),
            bm,
            catat(ul(["Persediaan motor 10 mengurangi kebutuhan motor jadi 40 sehingga kebutuhan roda turun jadi 2 × 40 = 80, bukan 100.",
                      "<b>Persediaan induk mengurangi kebutuhan dirinya dan semua komponen di bawahnya.</b>",
                      "Baut punya dua kebutuhan (160 di minggu 4 dari mesin, 280 di minggu 5 dari rangka). Stok 100 hanya menutup yang pertama."]), "Yang perlu diperhatikan"),
            jebak(["Kebutuhan neto dibandingkan dengan persediaan <b>akhir minggu sebelumnya</b>, bukan minggu yang sama.",
                   "Di minggu barang diterima, persediaan akhir dihitung setelah barang masuk dan kebutuhan keluar. Motor minggu 8, 10 + 40 − 50 = 0.",
                   "Barang berkode level lebih bawah baru boleh dihitung setelah <b>semua</b> induknya selesai."]),
        ]))

    # 1.7 ------------------------------------------------------------
    bfull = mrp.blok_mrp(J, "Catatan MRP lengkap CV Jati Mandiri (soal 4)", id_="jati-neto")
    L_.append(L("m-jati", "Rencana neto Jati Mandiri", "Latihan CV Jati Mandiri soal 4 · tujuh barang, delapan minggu",
        f"<p>Sekarang semua aturan dipakai sekaligus. Daun meja punya {mark('penerimaan terjadwal 20 unit di minggu 3')}, baut dipesan dalam kelipatan 500, dan persediaan dicatat sebagai persediaan akhir minggu. Tabel di bawah mengikuti urutan kode level, persis urutan yang dipakai di kertas.</p>",
        [
            tabel(["Kode", "Barang", "Waktu tunggu", "Persediaan di tangan", "Penerimaan terjadwal", "Ukuran lot"], [
                ["M", "Meja belajar", "1 minggu", 20, "–", "LFL"], ["T", "Daun meja", "2 minggu", 30, "20 unit di minggu 3", "LFL"],
                ["K", "Kaki meja", "1 minggu", 40, "–", "LFL"], ["L", "Laci", "1 minggu", 0, "–", "LFL"],
                ["B", "Badan laci", "2 minggu", 10, "–", "LFL"], ["P", "Pegangan laci", "1 minggu", 25, "–", "LFL"],
                ["S", "Baut", "1 minggu", 200, "–", "Kelipatan 500"],
            ], judul="Data soal"),
            bfull,
            cerita("Daun meja paling menarik di sini. Kebutuhan pertamanya 60 di minggu 5 karena meja yang dirakit hanya 60 (stok meja 20 sudah menutup sisanya). Penerimaan terjadwal 20 di minggu 3 membuat persediaan naik jadi 50, jadi <b>kebutuhan netonya hanya 60 − 50 = 10</b>, dilepas minggu 3."),
            tabel(["Barang", "Pesanan dilepas", "Jumlah"], [
                ["M · Meja belajar", "mg 5, mg 7", "60, 120"], ["T · Daun meja", "mg 3, mg 5", "10, 120"], ["K · Kaki meja", "mg 4, mg 6", "200, 480"],
                ["L · Laci", "mg 4, mg 6", "60, 120"], ["B · Badan laci", "mg 2, mg 4", "50, 120"], ["P · Pegangan laci", "mg 3, mg 5", "35, 120"],
                ["S · Baut", "mg 3, mg 5", "<b>1.000, 2.000</b>"],
            ], judul="Ringkasan jadwal pesanan (cocok dengan kunci dosen)", sorot=[6]),
            latihan([("Berapa kebutuhan bruto kaki meja di minggu 5?", 240, 0.5, "Meja dirakit 60 di minggu 5, jadi 4 × 60 = 240.", "unit"),
                     ("Berapa kebutuhan neto pegangan laci di minggu 4?", 35, 0.5, "Bruto 60 (dari laci), persediaan 25, jadi 60 − 25 = 35.", "unit"),
                     ("Berapa persediaan baut di akhir minggu 4?", 330, 0.5, "130 + 1.000 − 800 = 330.", "unit")]),
        ]))

    # 1.8 ------------------------------------------------------------
    bs = mrp.blok_mrp(J, "Catatan MRP baut saja", barang=["S"], id_="jati-baut")
    L_.append(L("m-baut", "Baut dan ukuran lot kelipatan", "Latihan CV Jati Mandiri soal 5",
        f"<p>Baut adalah barang yang paling banyak jebakannya. Kebutuhannya datang dari dua induk, persediaannya dipakai bergantian, dan {mark('pesanannya harus kelipatan 500')} sehingga selalu ada sisa yang terbawa ke minggu berikutnya.</p>",
        [
            tabel(["Minggu", "Asal kebutuhan bruto", "Hitungan", "Bruto"], [
                [3, "Pegangan dilepas 35 di minggu 3", "2 × 35", 70], [4, "Kaki dilepas 200 di minggu 4", "4 × 200", 800],
                [5, "Pegangan dilepas 120 di minggu 5", "2 × 120", 240], [6, "Kaki dilepas 480 di minggu 6", "4 × 480", 1920],
            ], judul="Kebutuhan bruto baut berasal dari dua induk"),
            bs,
            cerita("Minggu 4 kekurangannya 670. Kelipatan 500 terkecil yang menutup 670 adalah <b>1.000</b>, jadi sisanya 330 masuk persediaan. Minggu 5 butuh 240 dan cukup ditutup sisa itu. Minggu 6 kurangnya 1.830, dipesan <b>2.000</b>, sisa 170."),
            catat(f"<p class='j'><b>Baut dipesan 1.000 unit di minggu ke-3 dan 2.000 unit di minggu ke-5.</b> Persediaan akhir baut 170 unit.</p>", "Kalimat jawaban soal 5"),
            jebak(["Kelipatan lot berarti <b>dibulatkan ke atas</b>. Kekurangan 670 dipesan 1.000, bukan 500.",
                   "Sisa lot tidak hilang. Sisa itu menjadi persediaan dan mengurangi kebutuhan minggu berikutnya."]),
            latihan([("Kalau ukuran lot baut kelipatan 300, berapa baut dipesan untuk minggu 4?", 900, 0.5, "Kekurangan 670, kelipatan 300 terkecil yang ≥ 670 adalah 900.", "unit")]),
        ]))

    # 1.9 ------------------------------------------------------------
    JS = copy.deepcopy(J)
    JS["items"]["P"]["ss"] = 10
    bss = mrp.blok_mrp(JS, "Variasi pegangan laci dengan persediaan pengaman 10", barang=["P"], id_="jati-ss")
    L_.append(L("m-ss", "Persediaan pengaman dan pesanan terlambat", "Dua aturan tambahan yang muncul di soal ujian lama",
        f"<p>Dua bentuk soal sering menyelip di Tes II dan EAS. Pertama ada {mark('persediaan pengaman')}, yaitu stok minimum yang tidak boleh terpakai. Kedua ada pesanan yang menurut hitungan harus dilepas sebelum minggu 1.</p>",
        [
            cerita("<b>Persediaan pengaman (safety stock)</b> diperlakukan sebagai kebutuhan tambahan. Kebutuhan neto dihitung supaya persediaan akhir tidak turun di bawah angka itu. Ini cara yang dipakai kunci dosen Tes II 2023/2024, yaitu alas B kebutuhannya 370, persediaan 20, pengaman 15 sehingga yang diterima 365 dan sisa akhirnya tepat 15.",
                   "Contoh di bawah adalah <b>variasi</b> dari soal Jati Mandiri. Pegangan laci diberi persediaan pengaman 10, data lain tetap."),
            bss,
            cerita("Kebutuhan minggu 4 naik dari 35 jadi 45 karena 10 unit harus tetap tersisa. Setelah itu persediaan selalu 10, dan pesanan berikutnya cukup sebesar kebutuhannya."),
            kartu("Pesanan yang jatuh sebelum minggu 1", ul([
                "Kalau minggu dibutuhkan dikurangi waktu tunggu hasilnya 0 atau negatif, pesanan itu <b>terlambat (past due)</b>.",
                "Tulis di kolom tambahan \"Lewat\" atau \"minggu 0\", lalu tulis di jawaban bahwa pesanan harus segera dilepas atau jadwal produksi digeser.",
                "Contoh soalnya ada di EAS 2025 soal B1. Komponen U dibutuhkan 1.500 di minggu 3 dengan waktu tunggu 3 minggu, jadi harus dipesan di minggu 0. Pembahasannya di halaman Bonus."])),
            jebak(["Persediaan pengaman tidak dipakai untuk memenuhi kebutuhan. Yang bisa dipakai hanya persediaan di atas pengaman.",
                   "Penerimaan terjadwal berbeda dari pesanan terencana. Penerimaan terjadwal sudah pasti datang, jadi langsung menambah persediaan di minggu itu."]),
        ]))

    # 1.10 ------------------------------------------------------------
    gr = soal.LOT_GR
    def lot_rows(t):
        return [["Kebutuhan bruto", ""] + gr, ["Persediaan di tangan", t["OH"][0]] + t["OH"][1:],
                ["Kebutuhan neto", ""] + [x or "" for x in t["NR"][1:]], ["Penerimaan pesanan terencana", ""] + [x or "" for x in t["POR"][1:]],
                ["Pengiriman pesanan terencana", ""] + [x or "" for x in t["POL"][1:]] + []]
    lf, eq = lot["lfl"], lot["eoq_t"]
    lfr = lot_rows(lf); eqr = lot_rows(eq)
    for r in (lfr, eqr):  # POL index geser: POL[t] untuk t=1..10 ada di POL[1..10]
        pass
    def polfix(t):
        return [x or "" for x in t["POL"][1:11]]
    lfr[4] = ["Pengiriman pesanan terencana", ""] + polfix(lf)
    eqr[4] = ["Pengiriman pesanan terencana", ""] + polfix(eq)
    head = ["Baris", "Awal"] + [str(i) for i in range(1, 11)]
    L_.append(L("m-lot", "Lot sizing, LFL atau EOQ", "Contoh 5 slide",
        f"<p>Di Jati Mandiri hampir semua barang dipesan LFL, tepat sebesar kekurangannya. Akibatnya satu barang bisa dipesan berkali-kali. {mark('Lot sizing menimbang biaya pesan yang sering melawan biaya simpan yang menumpuk')}.</p>",
        [
            tabel(["Pola", "Biaya pesan atau setup", "Biaya simpan"], [["Pesan sering, jumlah kecil (LFL)", "<b>Besar</b>", "Kecil"], ["Pesan jarang, jumlah besar (EOQ)", "Kecil", "<b>Besar</b>"]], judul="Dua biaya yang saling tarik"),
            cerita("Contoh 5 slide memberi kebutuhan bruto 10 minggu, yaitu 35, 30, 40, 0, 10, 40, 30, 0, 30, 55. Persediaan awal 35, waktu tunggu 1 minggu, <b>biaya setup $100 per pesanan</b>, dan biaya simpan $1 per unit per minggu."),
            rumus(r"\begin{aligned} \bar d &= 270/10 = 27, \quad D = 27 \times 52 = 1.404 \\ H &= 1 \times 52 = 52 \\ EOQ &= \sqrt{2DS/H} = \sqrt{2 \times 1.404 \times 100 / 52} = 73{,}48 \approx 73 \end{aligned} \tag{5.7}", "EOQ dari data mingguan",
                  [[r"\bar d", "rata-rata kebutuhan per minggu"], ["D", "kebutuhan per tahun"], ["S", "biaya setup per pesanan"], ["H", "biaya simpan per unit per tahun"]]),
            tabel(head, lfr, judul="Lot for lot, 7 pesanan, persediaan selalu 0", kiri=[0]),
            tabel(head, eqr, judul="EOQ = 73, 4 pesanan", kiri=[0]),
            rumus(r"\begin{aligned} TC &= \text{jumlah pesanan} \times S + \textstyle\sum OH(t) \times h \\ TC_{LFL} &= 7 \times 100 + 0 = \$700 \\ TC_{EOQ} &= 4 \times 100 + 375 \times 1 = \$775 \end{aligned} \tag{5.8}", "Total biaya lot sizing"),
            catat(f"<p class='j'><b>LFL lebih murah ($700 dibanding $775).</b> EOQ menghemat biaya setup $300, tetapi menambah biaya simpan $375 karena kebutuhan hasil MRP tidak rata (ada minggu 0 dan minggu 55).</p>"),
            jebak(["Biaya simpan lot sizing memakai <b>jumlah persediaan akhir semua minggu</b> (375), bukan Q/2 seperti EOQ di CPMK4. Kolom Awal tidak ikut dijumlah.",
                   "Data mingguan harus diubah ke tahunan sebelum masuk rumus EOQ, atau keduanya dibiarkan mingguan. Jangan campur."]),
            latihan([("Berapa jumlah persediaan akhir EOQ dari minggu 1 sampai 10?", 375, 0.5, "0+43+3+3+66+26+69+69+39+57 = 375.", "unit"),
                     ("Kalau biaya setup naik jadi $150, berapa total biaya LFL?", 1050, 0.5, "7 pesanan × 150 = $1.050, biaya simpan 0.", "$")]),
        ]))

    # 1.11 ------------------------------------------------------------
    dt, dp = H["motor_dana_terima"], H["motor_dana_pesan"]
    def rekap(D):
        rows = []; tot = [0] * 9
        for k in "ABCDEFG":
            r = [f"{k} · {M['items'][k]['nama']}"]
            for t in range(1, 9):
                v = D[k].get(str(t), {}).get("total", 0)
                tot[t] += v; r.append(rb(v) if v else "")
            r.append(rb(sum(x["total"] for x in D[k].values())))
            rows.append(r)
        rows.append(["<b>Dana per minggu</b>"] + [f"<b>{rb(x)}</b>" for x in tot[1:]] + [f"<b>{rb(sum(tot))}</b>"])
        return rows
    hd = ["Barang"] + [str(i) for i in range(1, 9)] + ["Jumlah"]
    L_.append(L("m-dana", "MRP II, dana yang disediakan tiap minggu", "Contoh MRP II slide · konvensi ujian bayar saat pesan",
        f"<p>MRP I berhenti di jadwal pesanan. Bagian keuangan butuh satu jawaban lagi, yaitu {mark('berapa uang yang harus siap tiap minggu')}. Soal Tes II dan EAS hampir selalu menutup soal MRP dengan pertanyaan ini.</p>",
        [
            cerita("<b>MRP II (manufacturing resource planning)</b> memakai hasil MRP I untuk merencanakan semua sumber daya, yaitu tenaga kerja, mesin, dan uang. Untuk soal ujian, bagian yang dipakai adalah rencana uangnya.",
                   "Ada empat jenis biaya. Harga barang dibayar sekali tiap pesanan. Biaya pesan atau setup dibayar tiap kali memesan. Biaya simpan dibayar tiap minggu sebesar persediaan akhir. Biaya perakitan dibayar untuk barang yang dibuat sendiri."),
            rumus(r"\text{Dana}(t) = \text{harga} \times POL(t) + S \cdot [POL(t) > 0] + h \times OH(t) \tag{5.9}", "Dana per minggu, konvensi bayar saat pesan",
                  [["POL(t)", "jumlah pesanan yang dilepas di minggu t"], ["S", "biaya pesan per pesanan, dibayar di minggu pesanan dilepas"], ["h", "biaya simpan per unit per minggu"], ["OH(t)", "persediaan akhir minggu t"]]),
            kartu("Kapan harga dibayar", ul([
                "<b>Ikuti bunyi soal.</b> EAS 2024 menulis \"pembayaran dilakukan pada saat pesan\", dan kunci dosen Tes II 2023/2024 juga membayar di minggu pesanan dilepas.",
                "Kalau soal tidak menyebut, pakai <b>saat pesan</b> dan tulis asumsinya di lembar jawaban.",
                "Slide MRP II 2026 membayar harga di minggu barang <b>diterima</b>. Total uangnya sama, yang berubah hanya minggunya. Dua versinya ada di bawah."]), "catat"),
            tabel(["Barang", "Jenis", "Harga", "Simpan per minggu", "Pesan per unit", "Rakit per unit"], [
                ["A · Sepeda motor", "Dirakit", 100, 5, "–", 20], ["B · Roda", "Dirakit", 20, 1, "–", 5], ["C · Rangka", "Dibeli", 30, 2, 3, "–"],
                ["D · Mesin", "Dibeli", 50, 2, 5, "–"], ["E · Velg", "Dibeli", 10, 1, 1, "–"], ["F · Ban", "Dibeli", 8, 1, 1, "–"], ["G · Baut", "Dibeli", 1, "0,5", "0,5", "–"],
            ], judul="Data biaya slide (Rp ribu)"),
            tabel(hd, rekap(dp), judul="Versi bayar saat pesan (konvensi ujian), Rp ribu", kiri=[0], sorot=[7]),
            tabel(hd, rekap(dt), judul="Versi slide, harga dibayar saat diterima, Rp ribu", kiri=[0], sorot=[7]),
            rumus(r"\begin{aligned} \text{Rangka, saat pesan: } & \text{mg 5} = 30 \times 35 + 3 \times 35 + 2 \times 5 = 1.165 \\ \text{Rangka, saat diterima: } & \text{mg 5} = 3 \times 35 + 2 \times 5 = 115, \;\text{mg 7} = 30 \times 35 = 1.050 \end{aligned}", "Contoh hitung rangka (C)"),
            catat("<p class='j'>Contoh kalimat jawaban. <b>Dana yang harus disediakan paling besar di minggu 7 sebesar Rp4.850 ribu</b> (bayar saat pesan), total seluruhnya Rp11.865 ribu.</p>"),
            jebak(["Baca satuan biaya pesan. Slide menulis <b>per unit</b> (dikali jumlah unit), soal EAS menulis per pesanan (dibayar sekali tiap pesanan).",
                   "Biaya simpan per bulan di rencana mingguan dibagi 4 dulu. EAS 2025 memberi $0,2 per unit per bulan, jadi $0,05 per unit per minggu.",
                   "Biaya pesan hanya untuk barang dibeli, biaya perakitan hanya untuk barang dirakit."]),
            latihan([("Versi bayar saat pesan, berapa dana untuk mesin (D) di minggu 4? (Rp ribu)", 2200, 0.5, "Mesin dilepas 40 unit di minggu 4. 50 × 40 + 5 × 40 = 2.200.", "Rp ribu")]),
        ]))

    # 1.12 ------------------------------------------------------------
    L_.append(L("m-erp", "Dinamika MRP, MRP II, dan ERP", "Teori yang bisa keluar sebagai soal uraian",
        f"<p>Rencana MRP {mark('tidak pernah selesai sekali jalan')}. Pesanan bertambah, pemasok terlambat, catatan stok salah, dan tiap perubahan membuat seluruh tabel dihitung ulang.</p>",
        [
            tabel(["Konsep", "Artinya", "Contoh dari slide"], [
                ["System nervousness", "Perubahan kecil di atas memicu banyak perubahan di bawah", "Pesanan motor naik dari 50 jadi 55, semua komponen ikut berubah"],
                ["Time fences", "Jadwal terdekat dibekukan supaya tidak terus berubah", "Perubahan untuk minggu 1 dan 2 dialihkan ke minggu 3"],
                ["Pegging", "Melacak ke atas, kebutuhan komponen berasal dari induk dan pesanan mana", "Baut terlambat, ditelusuri sampai pesanan dealer"],
                ["Bucket dan bucketless", "Satuan waktu rencana, per minggu atau per waktu persis", "400 baut minggu 5 lawan 400 baut Selasa pukul 08.00"],
            ], judul="Dinamika MRP", kiri=[1, 2]),
            tabel(["Aspek", "MRP I", "MRP II", "ERP"], [
                ["Pertanyaan", "Bahan apa, berapa, kapan", "Ditambah tenaga kerja, mesin, dan uang", "Seluruh fungsi perusahaan dalam satu sistem"],
                ["Pengguna", "Produksi dan pembelian", "Ditambah keuangan dan SDM", "Semua bagian, sampai pemasok dan pelanggan"],
                ["Umpan balik", "Terbuka (open loop)", "Tertutup (closed loop), dicek ke kapasitas", "Terintegrasi dalam satu basis data"],
            ], judul="Dari MRP I ke ERP", kiri=[1, 2, 3]),
            catat(ul(["<b>MRP I</b> merencanakan bahan. <b>MRP II</b> memakai hasil MRP I untuk merencanakan tenaga kerja, mesin, dan uang dengan umpan balik.",
                      "<b>ERP</b> memperluas MRP II ke seluruh fungsi perusahaan (produksi, pembelian, keuangan, SDM, penjualan, distribusi) dalam satu basis data."]), "Kalimat siap tulis"),
        ]))

    # 1.13 ------------------------------------------------------------
    L_.append(L("m-kertas", "Urutan kerja soal MRP di kertas", "Template yang dipakai untuk semua soal MRP",
        f"<p>Soal MRP bernilai 40 sampai 50 dari 100 dan dikerjakan di kertas dalam waktu terbatas. {mark('Urutan yang tetap membuat tidak ada barang yang terlewat')}.</p>",
        [
            kartu("Urutan menulis jawaban", ol([
                "Tulis struktur produk dengan label level. Tandai barang yang muncul di dua tempat dan tentukan kode levelnya.",
                "Buat tabel data ringkas, yaitu kode, waktu tunggu, persediaan, penerimaan terjadwal, pengaman, dan ukuran lot.",
                "Gambar kerangka catatan MRP untuk semua barang sekaligus, urut kode level. Kolom Awal dan minggu 1 sampai minggu terakhir.",
                "Isi barang level 0 dari JPI. Kerjakan per minggu, yaitu bruto, neto, penerimaan, pengiriman, lalu persediaan.",
                "Turunkan ke level berikutnya. Kebutuhan bruto komponen = jumlah per induk × pengiriman pesanan induk di minggu yang sama.",
                "Untuk barang dengan dua induk, jumlahkan semua kebutuhan dari semua induk sebelum mengurangi persediaan.",
                "Kalau ada soal dana, buat tabel per minggu berisi harga × pesanan, biaya pesan, dan biaya simpan, lalu jumlahkan per minggu.",
                "Tulis kalimat jawaban dengan minggu dan jumlah, termasuk pesanan yang terlambat kalau ada.",
            ])),
            rangkum([
                "Kebutuhan neto = bruto + pengaman − persediaan minggu lalu − penerimaan terjadwal, minimal 0.",
                "Persediaan akhir = persediaan minggu lalu + penerimaan terjadwal + penerimaan terencana − bruto.",
                "Pengiriman pesanan = penerimaan digeser mundur sejauh waktu tunggu. Hasil ≤ 0 berarti terlambat.",
                "Kelipatan lot dibulatkan ke atas, sisanya masuk persediaan.",
                "Dana mengikuti soal, kalau soal diam bayar saat pesan.",
            ], "Rangkuman babak MRP"),
        ]))
    return dict(judul="CPMK5 · Rencana kebutuhan bahan", nomor="1", langkah=L_)
