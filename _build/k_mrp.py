import copy
from k_umum import *
import mrp, soal

J = soal.JATI
RJ = mrp.hitung(J)
HJ = RJ["H"]
M = soal.MOTOR
RM = mrp.hitung(M)
HM = RM["H"]
lot = H["lot"]


def soal_motor(fokus):
    dit = ["Gambarkan struktur produk dan buat BOM sepeda motor.",
           "Hitung jumlah setiap komponen untuk 50 sepeda motor, tanpa memperhatikan waktu dan persediaan.",
           "Susun rencana kebutuhan bruto, yaitu kapan tiap barang dibutuhkan dan kapan pesanannya dilepas, tanpa memperhitungkan persediaan.",
           "Susun catatan MRP (rencana kebutuhan neto) dengan memperhitungkan persediaan di tangan. Semua barang memakai ukuran lot LFL dan tidak ada penerimaan terjadwal.",
           "Hitung biaya setiap barang per minggu dan dana yang harus disediakan tiap minggu. Biaya dalam ribu rupiah, harga dibayar saat pesanan dilepas."]
    dit = [mark(d) if i + 1 == fokus else d for i, d in enumerate(dit)]
    return kartu_soal("PT Motor Maju",
        ["PT Motor Maju menerima pesanan <b>50 sepeda motor</b> yang harus selesai di <b>minggu 8</b>. Satu sepeda motor (A) dirakit dari <b>2 roda (B), 1 rangka (C), dan 1 mesin (D)</b>. Satu roda dirakit dari <b>1 velg (E) dan 1 ban (F)</b>. Baut (G) dibutuhkan <b>8 buah untuk setiap rangka</b> dan <b>4 buah untuk setiap mesin</b>. Sepeda motor dan roda dirakit sendiri, barang lainnya dibeli."],
        tabel=[("Data persediaan dan waktu tunggu", ["Barang", "A Motor", "B Roda", "C Rangka", "D Mesin", "E Velg", "F Ban", "G Baut"],
                [["Waktu tunggu (minggu)", 1, 1, 2, 3, 2, 1, 1], ["Persediaan di tangan", 10, 20, 5, 0, 10, 30, 100]]),
               ("Data biaya (ribu rupiah)", ["Barang", "Jenis", "Harga per unit", "Simpan per unit per minggu", "Pesan per unit", "Rakit per unit"],
                [["A · Sepeda motor", "Dirakit", 100, 5, "–", 20], ["B · Roda", "Dirakit", 20, 1, "–", 5], ["C · Rangka", "Dibeli", 30, 2, 3, "–"],
                 ["D · Mesin", "Dibeli", 50, 2, 5, "–"], ["E · Velg", "Dibeli", 10, 1, 1, "–"], ["F · Ban", "Dibeli", 8, 1, 1, "–"], ["G · Baut", "Dibeli", 1, "0,5", "0,5", "–"]])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def soal_jati(fokus):
    dit = ["Gambarkan struktur produk meja belajar dan tentukan kode level setiap barang. Baut dipakai di dua tempat, tentukan kode level terendahnya (low-level coding).",
           "Hitung jumlah total setiap komponen untuk seluruh pesanan (200 meja), tanpa memperhatikan waktu dan persediaan.",
           "Susun rencana kebutuhan bruto, yaitu kapan setiap barang dibutuhkan dan kapan pesanannya dilepas (tanpa memperhitungkan persediaan).",
           "Susun rencana kebutuhan neto dengan memperhitungkan persediaan di tangan, penerimaan terjadwal, dan ukuran lot.",
           "Berapa banyak baut yang harus dipesan, dan pada minggu ke berapa?"]
    dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
    return kartu_soal("CV Jati Mandiri",
        ["CV Jati Mandiri memproduksi meja belajar dengan struktur produk berikut. <b>1 meja belajar (M) = 1 daun meja (T), 4 kaki meja (K), dan 1 laci (L)</b>. <b>1 laci (L) = 1 badan laci (B) dan 1 pegangan laci (P)</b>. <b>Setiap kaki meja (K) dipasang dengan 4 baut (S)</b>, dan <b>setiap pegangan laci (P) dipasang dengan 2 baut (S)</b>.",
         "Pesanan yang diterima adalah <b>80 meja di minggu ke-6</b> dan <b>120 meja di minggu ke-8</b>. Persediaan di tangan dicatat sebagai persediaan akhir minggu."],
        tabel=[("Data barang", ["Kode", "Barang", "Waktu tunggu", "Persediaan di tangan", "Penerimaan terjadwal", "Ukuran lot"],
                [["M", "Meja belajar", "1 minggu", 20, "–", "Lot for lot"], ["T", "Daun meja", "2 minggu", 30, "<b>20 unit di minggu ke-3</b>", "Lot for lot"],
                 ["K", "Kaki meja", "1 minggu", 40, "–", "Lot for lot"], ["L", "Laci", "1 minggu", 0, "–", "Lot for lot"],
                 ["B", "Badan laci", "2 minggu", 10, "–", "Lot for lot"], ["P", "Pegangan laci", "1 minggu", 25, "–", "Lot for lot"],
                 ["S", "Baut", "1 minggu", 200, "–", "<b>Kelipatan 500</b>"]])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def soal_lot():
    return kartu_soal("Lot sizing satu komponen",
        ["Sebuah komponen punya kebutuhan bruto selama 10 minggu seperti tabel di bawah. <b>Persediaan awal 35 unit</b>, <b>waktu tunggu 1 minggu</b>, <b>biaya setup $100 setiap kali memesan</b>, dan <b>biaya simpan $1 per unit per minggu</b>. Tidak ada penerimaan terjadwal."],
        tabel=[("Kebutuhan bruto", ["Minggu"] + [str(i) for i in range(1, 11)], [["Kebutuhan bruto"] + soal.LOT_GR])],
        ditanya=["Susun rencana pesanan dengan teknik lot for lot (LFL) dan hitung total biayanya.",
                 "Hitung EOQ dari data mingguan tersebut, susun rencana pesanan dengan ukuran lot EOQ, dan hitung total biayanya.",
                 "Teknik mana yang lebih murah? Jelaskan alasannya."])


def ringkas_mrp(H_, P, kode, rows=("GR", "OH", "NR", "POR", "POL"), minggu=None):
    """Tabel ringkas hasil catatan MRP untuk kartu bawaan atau dibawa."""
    N = P["minggu"]
    mg = minggu or list(range(1, N + 1))
    lab = {"GR": "Bruto", "OH": "Persediaan", "NR": "Neto", "POR": "Penerimaan", "POL": "Pengiriman pesanan"}
    out = []
    for k in kode:
        h = H_[k]
        for r in rows:
            vals = []
            for t in mg:
                v = h["POL"].get(t, 0) if r == "POL" else h[r][t]
                s = rb(v) if (v or r == "OH") else ""
                vals.append(mark(s) if r == "POL" and v else s)
            out.append([f"{k} · {P['items'][k]['nama']}" if r == rows[0] else "", lab[r]] + vals)
    return ["Barang", "Baris"] + [str(t) for t in mg], out


def babak():
    L_ = []

    # 1.1 ------------------------------------------------------------
    L_.append(L("m-kenapa", "Kenapa ada MRP", "CPMK5 · rencana kebutuhan bahan",
        f"<p>Sebuah pabrik menerima pesanan {mark('50 sepeda motor yang harus selesai di minggu 8')}. Manajer produksinya langsung dihadapkan pada pertanyaan yang tidak bisa dijawab dengan ramalan. Berapa roda, rangka, dan baut yang harus disiapkan, dan kapan masing-masing harus dipesan supaya motornya selesai tepat waktu?</p>",
        [
            cerita(
                "Kebutuhan barang yang dijual ke pelanggan biasanya diramal karena permintaan pelanggan memang tidak pasti. Kebutuhan roda berbeda. Begitu jumlah motor sudah pasti, jumlah roda tinggal dikali dua. <b>Permintaan yang bisa dihitung dari permintaan barang lain disebut permintaan dependen</b>, sedangkan permintaan motor dari pelanggan disebut permintaan independen.",
                "<b>Material requirements planning (MRP) adalah cara menghitung permintaan dependen itu</b>, lengkap dengan waktunya. MRP menjawab tiga pertanyaan sekaligus, yaitu barang apa yang dibutuhkan, berapa banyak, dan kapan harus dipesan atau mulai dibuat.",
                "Supaya bisa jalan, MRP butuh tiga bahan. Pertama <b>jadwal induk produksi (JPI)</b>, yaitu berapa produk akhir yang harus selesai di minggu berapa. Kedua <b>struktur produk atau BOM</b>, yaitu resep satu produk. Ketiga <b>catatan persediaan</b> tiap barang, yaitu stok di gudang, barang yang sudah dipesan, waktu tunggu, dan aturan ukuran pesanan. Di soal, ketiga bahan ini selalu diberikan dalam bentuk kalimat dan satu tabel data, jadi tugas pertama di kertas adalah memilahnya.",
            ),
            tabel(["Bahan MRP", "Isinya", "Bentuknya di soal"], [
                ["Jadwal induk produksi (JPI)", "Produk akhir, jumlah, minggu selesai", "\"pesanan 50 sepeda motor di minggu 8\""],
                ["Struktur produk dan BOM", "Komponen penyusun dan jumlah per induk", "\"satu motor dirakit dari 2 roda, 1 rangka, 1 mesin\""],
                ["Catatan persediaan", "Persediaan di tangan, penerimaan terjadwal, waktu tunggu, ukuran lot", "Tabel waktu tunggu, persediaan, penerimaan terjadwal, ukuran lot"],
            ], judul="Tiga bahan MRP dan letaknya di soal", kiri=[1, 2]),
            tabel(["Permintaan", "Contoh", "Cara mendapat angkanya"], [
                ["Independen", "Sepeda motor dari pelanggan", "Diramal atau dari pesanan"],
                ["Dependen", "Roda, rangka, baut", "Dihitung dari jumlah induknya"],
            ], judul="Dua jenis permintaan"),
            alur([
                ("1. Struktur produk", "Gambar resepnya, tentukan level tiap barang.", "Membawa jumlah per induk dan kode level"),
                ("2. Rencana bruto", "Kapan tiap barang dibutuhkan dan dipesan, gudang dianggap kosong.", "Membawa pola waktu"),
                ("3. Rencana neto", "Kurangi persediaan dan penerimaan terjadwal, terapkan ukuran lot.", "Membawa jadwal pesanan"),
                ("4. Biaya dan dana", "Hitung uang yang disiapkan tiap minggu.", "Jawaban soal dana"),
            ]),
            kartu("Urutan halaman babak ini", ul([
                "Langkah 1.2 sampai 1.6 menyelesaikan <b>satu kasus utuh, PT Motor Maju</b>, dari struktur produk sampai dana per minggu.",
                "Langkah 1.7 sampai 1.10 adalah <b>latihan CV Jati Mandiri</b> dengan penerimaan terjadwal dan lot kelipatan.",
                "Langkah 1.11 dan 1.12 membahas persediaan pengaman, pesanan terlambat, dan lot sizing LFL lawan EOQ.",
                "Tiap halaman memuat soal utuhnya sendiri. Hasil yang dipakai halaman berikutnya ditampilkan lagi di kartu <b>Bawaan</b>."])),
            rangkum([
                "MRP dipakai untuk <b>permintaan dependen</b>, yaitu komponen yang jumlahnya ikut produk akhir.",
                "Tiga pertanyaan MRP adalah <b>apa, berapa, dan kapan</b>.",
                "Tiga bahan MRP adalah <b>JPI, struktur produk atau BOM, dan catatan persediaan</b>.",
                "Urutan kerja di soal selalu struktur produk, rencana bruto, rencana neto, lalu biaya.",
            ]),
        ]))

    # 1.2 ------------------------------------------------------------
    L_.append(L("m-struktur", "Struktur produk dan BOM", "PT Motor Maju · butir 1",
        f"<p>Sebelum menghitung apa pun, resep produknya harus kelihatan utuh. {mark('Struktur produk adalah gambar resep itu')}, dan angka di dalam kurung menunjukkan jumlah per satu unit induk langsung, bukan per produk akhir.</p>",
        [
            soal_motor(1),
            cerita("Gambar dimulai dari produk akhir di puncak, yaitu <b>level 0</b>. Barang yang langsung menyusunnya ada di level 1, penyusun barang level 1 ada di level 2, dan seterusnya. <b>Barang yang muncul di dua tempat (baut) digambar di dua tempat juga</b> karena dua induknya memakai jumlah yang berbeda.",
                   "Baca kalimat soal satu per satu. \"Satu motor dirakit dari 2 roda\" berarti roda di bawah motor dengan angka (2). \"Baut 8 buah untuk setiap rangka\" berarti baut di bawah <b>rangka</b> dengan angka (8), bukan di bawah motor."),
            pohon(M, judul="Struktur produk sepeda motor", cat="Kotak kuning menandai barang yang punya lebih dari satu induk. Huruf L menunjukkan level tempat kotak itu berada."),
            tabel(["Level", "Kode", "Barang", "Induk", "Jumlah per induk", "Sumber"], [
                [0, "A", "Sepeda motor", "–", "–", "Dirakit"], [1, "B", "Roda", "A", 2, "Dirakit"], [1, "C", "Rangka", "A", 1, "Dibeli"],
                [1, "D", "Mesin", "A", 1, "Dibeli"], [2, "E", "Velg", "B", 1, "Dibeli"], [2, "F", "Ban", "B", 1, "Dibeli"],
                [2, "G", "Baut", "C", 8, "Dibeli"], [2, "G", "Baut", "D", 4, "Dibeli"],
            ], judul="BOM bertingkat untuk 1 sepeda motor"),
            cerita("<b>BOM adalah versi tabel dari struktur produk.</b> Kolom sumber nanti menentukan biaya, yaitu barang dirakit kena biaya perakitan dan barang dibeli kena biaya pesan. Komponen dengan dua induk ditulis dua baris lalu dijumlahkan saat menghitung."),
            catat(ul(["Gambar pohon dengan produk akhir di atas, tulis kode, nama, dan angka dalam kurung di tiap kotak.",
                      "Tulis label <b>Level 0, Level 1, Level 2</b> di sisi kiri gambar.",
                      "Kalau soal minta BOM, salin pohonnya jadi tabel Level, Kode, Barang, Induk, Jumlah per induk."])),
            jebak(["Angka dalam kurung adalah <b>jumlah per induk langsung</b>. Velg 1 per roda, jadi per motor velgnya 2.",
                   "Baut punya dua induk dengan angka berbeda (8 dan 4), jadi tidak boleh digabung jadi satu kotak."]),
            dibawa("struktur produk", ["Barang", "Induk dan jumlah per induk", "Level"], [["B Roda", "A (2)", 1], ["C Rangka", "A (1)", 1], ["D Mesin", "A (1)", 1], ["E Velg", "B (1)", 2], ["F Ban", "B (1)", 2], ["G Baut", mark("C (8) dan D (4)"), 2]], kiri=[1]),
        ]))

    # 1.3 ------------------------------------------------------------
    L_.append(L("m-jumlah", "Menghitung jumlah komponen", "PT Motor Maju · butir 2",
        f"<p>Sebelum memasukkan waktu, ada pertanyaan yang lebih sederhana. Untuk seluruh pesanan, berapa banyak tiap komponen? {mark('Hitungannya turun level demi level')} karena tiap komponen dikalikan dengan kebutuhan induk langsungnya.</p>",
        [
            soal_motor(2),
            bawaan("struktur produk", ["Barang", "Induk dan jumlah per induk", "Level"], [["B Roda", "A (2)", 1], ["C Rangka", "A (1)", 1], ["D Mesin", "A (1)", 1], ["E Velg", "B (1)", 2], ["F Ban", "B (1)", 2], ["G Baut", mark("C (8) dan D (4)"), 2]], kiri=[1]),
            rumus(r"\text{Kebutuhan komponen} = \text{jumlah per induk} \times \text{kebutuhan induk} \tag{5.1}", "Rumus kebutuhan komponen",
                  [[r"\text{jumlah per induk}", "angka dalam kurung di struktur produk"], [r"\text{kebutuhan induk}", "kebutuhan barang satu level di atasnya"]]),
            tabel(["Urutan", "Komponen", "Dihitung dari", "Perhitungan", "Jumlah"], [
                [1, "B · Roda", "50 motor", "2 × 50", 100], [2, "C · Rangka", "50 motor", "1 × 50", 50], [3, "D · Mesin", "50 motor", "1 × 50", 50],
                [4, "E · Velg", "100 roda", "1 × 100", 100], [5, "F · Ban", "100 roda", "1 × 100", 100], [6, "G · Baut", "50 rangka dan 50 mesin", "8 × 50 + 4 × 50", "<b>600</b>"]],
                judul="Jawaban butir 2, dihitung level demi level", sorot=[5]),
            cerita("Velg dihitung dari <b>jumlah roda (100)</b>, bukan dari jumlah motor. Baut dihitung dari dua induknya lalu dijumlahkan, 8 × 50 = 400 dari rangka dan 4 × 50 = 200 dari mesin."),
            jebak(["Menulis velg 1 × 50 = 50 adalah kesalahan paling sering. Induk velg adalah roda, dan rodanya 100.",
                   "Butir ini sengaja mengabaikan persediaan. Persediaan baru dipakai di rencana neto."]),
            latihan([("Kalau pesanannya 80 motor, berapa total baut?", 960, 0.5, "Rangka 80 dan mesin 80, jadi 8 × 80 + 4 × 80 = 960.", "buah"),
                     ("Kalau satu roda butuh 36 jari-jari, berapa jari-jari untuk 50 motor?", 3600, 0.5, "Roda 100, jadi 36 × 100 = 3.600.", "buah")]),
        ]))

    # 1.4 ------------------------------------------------------------
    bm = mrp.blok_mrp(M, "Rencana kebutuhan bruto PT Motor Maju", bruto=True, id_="motor-bruto")
    L_.append(L("m-bruto", "Waktu tunggu dan rencana bruto", "PT Motor Maju · butir 3",
        f"<p>Jumlah sudah ketemu, tetapi pemasok tidak bisa dikirimi \"600 baut, kapan saja\". Tiap barang butuh waktu untuk dibuat atau dikirim. {mark('Rencana bruto menelusuri waktu itu mundur dari minggu pesanan')}, dengan anggapan gudang kosong.</p>",
        [
            soal_motor(3),
            cerita("<b>Waktu tunggu (lead time)</b> barang yang dibuat sendiri adalah lama pemindahan, penyetelan, dan perakitan. Untuk barang yang dibeli, waktu tunggunya adalah jarak antara pesanan dikirim dan barang tersedia.",
                   "Tiap barang punya dua baris. Baris <b>tanggal dibutuhkan</b> menunjukkan minggu barang harus ada. Baris <b>tanggal pengiriman pesanan</b> menunjukkan minggu pesanannya dilepas, yaitu tanggal dibutuhkan digeser mundur sejauh waktu tunggu.",
                   "Kuncinya ada di cara menurunkan kebutuhan ke komponen. <b>Komponen dibutuhkan saat induknya mulai dikerjakan</b>, yaitu di minggu pengiriman pesanan induk. Motor untuk minggu 8 mulai dirakit di minggu 7, jadi roda, rangka, dan mesin dibutuhkan di minggu 7."),
            rumus(r"\text{Pengiriman pesanan}(t - LT) = \text{Tanggal dibutuhkan}(t) \tag{5.2}", "Rumus pergeseran waktu tunggu",
                  [["t", "minggu barang dibutuhkan"], ["LT", "waktu tunggu barang itu"]]),
            bm,
            tabel(["Barang", "Waktu tunggu", "Dibutuhkan", "Pesan dilepas"], [
                ["A · Sepeda motor", 1, "50 (mg 8)", "mg 7"], ["B · Roda", 1, "100 (mg 7)", "mg 6"], ["C · Rangka", 2, "50 (mg 7)", "mg 5"],
                ["D · Mesin", 3, "50 (mg 7)", "mg 4"], ["E · Velg", 2, "100 (mg 6)", "mg 4"], ["F · Ban", 1, "100 (mg 6)", "mg 5"],
                ["G · Baut", 1, "200 (mg 4, dari mesin), 400 (mg 5, dari rangka)", "mg 3, mg 4"]], judul="Ringkasan jawaban butir 3", kiri=[2]),
            cerita("Jalur terpanjang ada di motor, mesin, lalu baut untuk mesin. <b>Baut untuk mesin dipesan paling awal, yaitu minggu 3.</b>"),
            jebak(["Kebutuhan komponen diambil dari baris <b>pengiriman pesanan induk</b>, bukan dari baris dibutuhkan induk.",
                   "Baut punya dua kebutuhan di minggu berbeda karena dua induknya dipesan di minggu berbeda (mesin minggu 4, rangka minggu 5)."]),
        ]))

    # 1.5 ------------------------------------------------------------
    bn = mrp.blok_mrp(M, "Catatan MRP PT Motor Maju", id_="motor-neto")
    hd, rr = ringkas_mrp(HM, M, list("ABCDEFG"), rows=("OH", "POR", "POL"), minggu=list(range(1, 9)))
    L_.append(L("m-baris", "Enam baris catatan MRP", "PT Motor Maju · butir 4",
        f"<p>Rencana bruto menganggap gudang kosong. Padahal PT Motor Maju masih punya 10 motor jadi, 20 roda, dan 100 baut. {mark('Rencana neto memasukkan persediaan itu')}, dan hasilnya merambat ke semua komponen di bawahnya.</p>",
        [
            soal_motor(4),
            tabel(["Baris", "Simbol", "Artinya"], [
                ["Kebutuhan bruto", "GR", "Kebutuhan total di minggu itu, dari pesanan atau dari induk"],
                ["Penerimaan terjadwal", "SR", "Pesanan lama yang sudah dilepas dan pasti tiba di minggu itu"],
                ["Persediaan di tangan", "OH", "Sisa di gudang pada <b>akhir</b> minggu"],
                ["Kebutuhan neto", "NR", "Kekurangan yang harus ditutup pesanan baru"],
                ["Penerimaan pesanan terencana", "POR", "Jumlah yang diterima, setelah aturan ukuran lot"],
                ["Pengiriman pesanan terencana", "POL", "Minggu pesanan dilepas, yaitu POR digeser mundur sejauh LT"],
            ], judul="Enam baris catatan MRP", kiri=[2]),
            rumus(r"\begin{aligned} NR(t) &= \max\left(0,\; GR(t) + SS - OH(t-1) - SR(t)\right) & (5.3) \\ OH(t) &= OH(t-1) + SR(t) + POR(t) - GR(t) & (5.4) \\ POL(t - LT) &= POR(t) & (5.5) \\ GR_{\text{komponen}}(t) &= \textstyle\sum \text{jumlah per induk} \times POL_{\text{induk}}(t) & (5.6) \end{aligned}", "Empat rumus catatan MRP",
                  [["OH(t-1)", "persediaan akhir minggu sebelumnya, minggu 0 = persediaan awal"], ["SS", "persediaan pengaman, nol kalau soal tidak menyebut"],
                   ["POR(t)", "sama dengan NR(t) kalau LFL, atau kelipatan lot terkecil yang menutup NR(t)"]]),
            cerita("Cara memakai tabel di bawah. Tekan <b>Maju</b> berkali-kali dan perhatikan sel kuning. Bingkai hijau menunjukkan sel yang dipakai untuk menghitungnya. Tombol nama barang melompat ke barang itu, dan <b>Selesaikan barang ini</b> mengisi sisa barang yang sedang dikerjakan."),
            bn,
            catat(ul(["Persediaan motor 10 mengurangi kebutuhan motor jadi 40 sehingga kebutuhan roda turun jadi 2 × 40 = 80, bukan 100.",
                      "<b>Persediaan induk mengurangi kebutuhan dirinya dan semua komponen di bawahnya.</b>",
                      "Baut punya dua kebutuhan (160 di minggu 4 dari mesin, 280 di minggu 5 dari rangka). Stok 100 hanya menutup yang pertama."]), "Yang perlu diperhatikan"),
            jebak(["Kebutuhan neto dibandingkan dengan persediaan <b>akhir minggu sebelumnya</b>, bukan minggu yang sama.",
                   "Di minggu barang diterima, persediaan akhir dihitung setelah barang masuk dan kebutuhan keluar. Motor minggu 8, 10 + 40 − 50 = 0.",
                   "Barang berkode level lebih bawah baru boleh dihitung setelah <b>semua</b> induknya selesai."]),
            dibawa("hasil catatan MRP untuk hitungan dana", hd, rr, teks="Tiga baris ini yang dipakai untuk menghitung biaya. Pengiriman pesanan (distabilo) menentukan kapan harga dan biaya pesan dibayar, persediaan menentukan biaya simpan.", kiri=[0, 1]),
        ]))

    # 1.6 ------------------------------------------------------------
    bd = mrp.blok_dana(M, soal.MOTOR_BIAYA_SLIDE, "pesan", "Dana per minggu PT Motor Maju (ribu rupiah)", id_="motor-dana", satuan="")
    dt = H["motor_dana_terima"]
    tot_t = [sum(dt[k].get(str(t), {}).get("total", 0) for k in dt) for t in range(1, 9)]
    dp = H["motor_dana_pesan"]
    tot_p = [sum(dp[k].get(str(t), {}).get("total", 0) for k in dp) for t in range(1, 9)]
    L_.append(L("m-dana", "Biaya dan dana per minggu (MRP II)", "PT Motor Maju · butir 5",
        f"<p>Jadwal pesanan sudah jadi. Bagian keuangan butuh satu jawaban lagi, yaitu {mark('berapa uang yang harus siap tiap minggu')}. Soal MRP hampir selalu ditutup dengan pertanyaan ini.</p>",
        [
            soal_motor(5),
            cerita("<b>MRP II (manufacturing resource planning)</b> memakai hasil MRP I untuk merencanakan semua sumber daya, yaitu tenaga kerja, mesin, dan uang. Untuk soal, bagian yang dipakai adalah rencana uangnya.",
                   "Ada empat jenis biaya. <b>Harga</b> dibayar sebesar harga × jumlah yang dipesan. <b>Biaya pesan</b> dibayar tiap kali memesan, per pesanan atau per unit sesuai soal. <b>Biaya simpan</b> dibayar tiap minggu sebesar biaya simpan × persediaan akhir. <b>Biaya perakitan</b> hanya untuk barang yang dirakit sendiri.",
                   "Tabel di bawah sudah memuat hasil catatan MRP dari langkah 1.5 (sel hijau muda), jadi semua angka yang dibutuhkan ada di satu tabel. Tekan <b>Maju</b> untuk mengisi biaya sel demi sel."),
            rumus(r"\text{Dana}(t) = \text{harga} \times POL(t) + \text{biaya pesan} + h \times OH(t) + \text{rakit} \times POL(t) \tag{5.9}", "Dana per minggu, harga dibayar saat pesan",
                  [["POL(t)", "jumlah pesanan yang dilepas di minggu t"], [r"\text{biaya pesan}", "per pesanan (sekali) atau per unit × POL(t), sesuai soal"], ["h", "biaya simpan per unit per minggu"], ["OH(t)", "persediaan akhir minggu t"]]),
            bd,
            catat("<p class='j'><b>Dana yang harus disediakan</b> minggu 1 sampai 8 berturut-turut " + ", ".join(rb(x) for x in tot_p) + f" ribu rupiah, total <b>{rb(sum(tot_p))} ribu rupiah</b>. Dana terbesar di minggu 7 karena motor (40 unit) mulai dirakit dan harganya dibayar di minggu itu.</p>"),
            kartu("Kalau soal bilang harga dibayar saat barang diterima",
                  "<p class='j'>Harga dan biaya perakitan pindah dari minggu pengiriman pesanan ke minggu penerimaan (digeser maju sejauh waktu tunggu). Biaya pesan dan biaya simpan tidak pindah. <b>Totalnya tetap sama</b>, yang berubah hanya minggunya.</p>"
                  + tabel_html(["Versi"] + [str(t) for t in range(1, 9)] + ["Total"],
                               [["Bayar saat pesan"] + [rb(x) for x in tot_p] + [rb(sum(tot_p))], ["Bayar saat diterima"] + [rb(x) for x in tot_t] + [rb(sum(tot_t))]], kiri=[0]), "catat"),
            jebak(["Baca satuan biaya pesan. Di kasus ini <b>per unit</b> (dikali jumlah unit), di banyak soal lain <b>per pesanan</b> (dibayar sekali).",
                   "Biaya simpan per bulan di rencana mingguan dibagi 4 dulu. $0,2 per unit per bulan menjadi $0,05 per unit per minggu.",
                   "Biaya pesan hanya untuk barang dibeli, biaya perakitan hanya untuk barang dirakit."]),
            latihan([("Berapa dana untuk mesin (D) di minggu 4? (ribu rupiah)", 2200, 0.5, "Mesin dilepas 40 unit di minggu 4. 50 × 40 + 5 × 40 = 2.200, persediaan mesin 0 jadi biaya simpan 0.", "ribu"),
                     ("Berapa dana untuk rangka (C) di minggu 5? (ribu rupiah)", 1165, 0.5, "30 × 35 + 3 × 35 + 2 × 5 = 1.050 + 105 + 10 = 1.165.", "ribu")]),
        ]))

    # 1.7 ------------------------------------------------------------
    L_.append(L("m-jati12", "Latihan Jati Mandiri, struktur dan jumlah", "CV Jati Mandiri · butir 1 dan 2",
        f"<p>Latihan ini memakai semua aturan sekaligus. Baut dipakai di kaki meja dan di pegangan laci sehingga muncul di dua level berbeda. {mark('Low-level coding memberi satu kode level untuk tiap barang, yaitu level paling bawah tempat barang itu muncul')}.</p>",
        [
            soal_jati([1, 2]),
            pohon(J, judul="Butir 1. Struktur produk meja belajar", llc={"S": 3}, cat="Baut tampil di level 2 (di bawah kaki) dan level 3 (di bawah pegangan). Kode levelnya 3."),
            cerita("Kenapa kode level penting? Kalau baut dihitung di level 2 dulu, kebutuhan dari pegangan laci belum ada sehingga persediaan baut bisa terpakai dua kali. Dengan kode level 3, <b>baut dihitung paling akhir, setelah semua kebutuhan dari dua induknya terkumpul</b>."),
            tabel(["Kode level", "Barang", "Alasan"], [
                [0, "M · Meja belajar", "Produk akhir"], [1, "T · Daun meja, K · Kaki meja, L · Laci", "Langsung di bawah meja"],
                [2, "B · Badan laci, P · Pegangan laci", "Di bawah laci"], [3, "S · Baut", "Muncul di level 2 dan 3, diambil yang terbawah"],
            ], judul="Kode level tiap barang", kiri=[1, 2]),
            catat("<p class='j'>Kalimat jawaban butir 1. <b>Baut muncul di level 2 (komponen kaki meja) dan level 3 (komponen pegangan laci) sehingga kode levelnya 3 dan dihitung paling akhir.</b></p>"),
            rumus(r"\begin{aligned} \text{Total meja} &= 80 + 120 = 200 \\ K &= 4 \times 200 = 800 \\ S &= 4 \times 800 + 2 \times 200 = 3.600 \end{aligned}", "Butir 2. Contoh hitung"),
            tabel(["Komponen", "Perhitungan", "Jumlah"], [["T · Daun meja", "1 × 200", 200], ["K · Kaki meja", "4 × 200", 800], ["L · Laci", "1 × 200", 200],
                                                          ["B · Badan laci", "1 × 200 laci", 200], ["P · Pegangan laci", "1 × 200 laci", 200], ["S · Baut", "4 × 800 + 2 × 200", "<b>3.600</b>"]],
                  judul="Jawaban butir 2", sorot=[5]),
            jebak(["Baut dari kaki dihitung dari <b>jumlah kaki (800)</b>, bukan dari jumlah meja."]),
            latihan([("Kalau pesanan hanya 80 meja, berapa baut?", 1440, 0.5, "Kaki 4 × 80 = 320, pegangan 80. Baut 4 × 320 + 2 × 80 = 1.440.", "buah")]),
        ]))

    # 1.8 ------------------------------------------------------------
    bj = mrp.blok_mrp(J, "Butir 3. Rencana kebutuhan bruto", bruto=True, id_="jati-bruto")
    L_.append(L("m-jati3", "Latihan Jati Mandiri, rencana bruto", "CV Jati Mandiri · butir 3",
        f"<p>Rencana bruto menelusuri waktu mundur dari minggu pesanan meja. {mark('Gudang dianggap kosong')}, jadi persediaan, penerimaan terjadwal, dan ukuran lot belum dipakai.</p>",
        [
            soal_jati([3]),
            bawaan("struktur produk dan waktu tunggu", ["Barang", "Induk dan jumlah per induk", "Waktu tunggu", "Kode level"],
                   [["M Meja", "–", 1, 0], ["T Daun meja", "M (1)", 2, 1], ["K Kaki meja", "M (4)", 1, 1], ["L Laci", "M (1)", 1, 1], ["B Badan laci", "L (1)", 2, 2], ["P Pegangan laci", "L (1)", 1, 2], ["S Baut", mark("K (4) dan P (2)"), 1, 3]], kiri=[1]),
            bj,
            tabel(["Barang", "Dibutuhkan", "Pesan dilepas"], [
                ["M · Meja", "80 (mg 6), 120 (mg 8)", "mg 5, mg 7"], ["T · Daun meja", "80 (mg 5), 120 (mg 7)", "mg 3, mg 5"],
                ["K · Kaki meja", "320 (mg 5), 480 (mg 7)", "mg 4, mg 6"], ["L · Laci", "80 (mg 5), 120 (mg 7)", "mg 4, mg 6"],
                ["B · Badan laci", "80 (mg 4), 120 (mg 6)", "mg 2, mg 4"], ["P · Pegangan laci", "80 (mg 4), 120 (mg 6)", "mg 3, mg 5"],
                ["S · Baut", "160 (mg 3), 1.280 (mg 4), 240 (mg 5), 1.920 (mg 6)", "mg 2, 3, 4, 5"],
            ], judul="Ringkasan jawaban butir 3", kiri=[1]),
            jebak(["Baut punya empat kebutuhan karena dua induknya (kaki dan pegangan) masing-masing punya dua pesanan."]),
            latihan([("Di rencana bruto, berapa baut yang dibutuhkan di minggu 4?", 1280, 0.5, "Kaki dipesan 320 di minggu 4, jadi 4 × 320 = 1.280 baut.", "buah"),
                     ("Di minggu berapa pesanan badan laci pertama dilepas?", 2, 0.1, "Badan laci dibutuhkan minggu 4 (pengiriman laci), waktu tunggu 2, jadi dilepas minggu 2.", "minggu")]),
        ]))

    # 1.9 ------------------------------------------------------------
    bfull = mrp.blok_mrp(J, "Butir 4. Catatan MRP lengkap", id_="jati-neto")
    hd, rr = ringkas_mrp(HJ, J, ["K", "P"], rows=("POL",), minggu=list(range(1, 9)))
    L_.append(L("m-jati4", "Latihan Jati Mandiri, rencana neto", "CV Jati Mandiri · butir 4",
        f"<p>Sekarang persediaan, penerimaan terjadwal, dan ukuran lot ikut dihitung. Daun meja punya {mark('penerimaan terjadwal 20 unit di minggu 3')}, dan baut dipesan dalam kelipatan 500. Tabel di bawah mengikuti urutan kode level.</p>",
        [
            soal_jati([4]),
            bfull,
            cerita("Daun meja paling menarik di sini. Kebutuhan pertamanya 60 di minggu 5 karena meja yang dirakit hanya 60 (stok meja 20 sudah menutup sisanya). Penerimaan terjadwal 20 di minggu 3 membuat persediaan naik jadi 50, jadi <b>kebutuhan netonya hanya 60 − 50 = 10</b>, dilepas minggu 3."),
            tabel(["Barang", "Pesanan dilepas", "Jumlah"], [
                ["M · Meja belajar", "mg 5, mg 7", "60, 120"], ["T · Daun meja", "mg 3, mg 5", "10, 120"], ["K · Kaki meja", "mg 4, mg 6", "200, 480"],
                ["L · Laci", "mg 4, mg 6", "60, 120"], ["B · Badan laci", "mg 2, mg 4", "50, 120"], ["P · Pegangan laci", "mg 3, mg 5", "35, 120"],
                ["S · Baut", "mg 3, mg 5", "<b>1.000, 2.000</b>"],
            ], judul="Ringkasan jadwal pesanan", sorot=[6]),
            latihan([("Berapa kebutuhan bruto kaki meja di minggu 5?", 240, 0.5, "Meja dirakit 60 di minggu 5, jadi 4 × 60 = 240.", "unit"),
                     ("Berapa kebutuhan neto pegangan laci di minggu 4?", 35, 0.5, "Bruto 60 (dari laci), persediaan 25, jadi 60 − 25 = 35.", "unit")]),
            dibawa("pengiriman pesanan induk baut", hd, rr, teks="Baut dihitung dari pesanan kaki meja dan pegangan laci. Angka yang distabilo ini yang dikali 4 dan 2 di langkah berikutnya.", kiri=[0, 1]),
        ]))

    # 1.10 ------------------------------------------------------------
    bs = mrp.blok_mrp(J, "Butir 5. Catatan MRP baut", barang=["S"], id_="jati-baut")
    L_.append(L("m-jati5", "Latihan Jati Mandiri, baut kelipatan 500", "CV Jati Mandiri · butir 5",
        f"<p>Baut adalah barang yang paling banyak jebakannya. Kebutuhannya datang dari dua induk, persediaannya dipakai bergantian, dan {mark('pesanannya harus kelipatan 500')} sehingga selalu ada sisa yang terbawa ke minggu berikutnya.</p>",
        [
            soal_jati([5]),
            bawaan("pengiriman pesanan kaki meja dan pegangan laci", hd, rr, kiri=[0, 1]),
            tabel(["Minggu", "Asal kebutuhan bruto", "Hitungan", "Bruto"], [
                [3, "Pegangan dilepas 35 di minggu 3", "2 × 35", 70], [4, "Kaki dilepas 200 di minggu 4", "4 × 200", 800],
                [5, "Pegangan dilepas 120 di minggu 5", "2 × 120", 240], [6, "Kaki dilepas 480 di minggu 6", "4 × 480", 1920],
            ], judul="Kebutuhan bruto baut dari dua induk"),
            bs,
            cerita("Minggu 4 kekurangannya 670. Kelipatan 500 terkecil yang menutup 670 adalah <b>1.000</b>, jadi sisanya 330 masuk persediaan. Minggu 5 butuh 240 dan cukup ditutup sisa itu. Minggu 6 kurangnya 1.830, dipesan <b>2.000</b>, sisa 170."),
            catat("<p class='j'><b>Baut dipesan 1.000 unit di minggu ke-3 dan 2.000 unit di minggu ke-5.</b> Persediaan akhir baut 170 unit.</p>", "Kalimat jawaban butir 5"),
            jebak(["Kelipatan lot berarti <b>dibulatkan ke atas</b>. Kekurangan 670 dipesan 1.000, bukan 500.",
                   "Sisa lot tidak hilang. Sisa itu menjadi persediaan dan mengurangi kebutuhan minggu berikutnya."]),
            latihan([("Kalau ukuran lot baut kelipatan 300, berapa baut dipesan untuk minggu 4?", 900, 0.5, "Kekurangan 670, kelipatan 300 terkecil yang ≥ 670 adalah 900.", "unit")]),
        ]))

    # 1.11 ------------------------------------------------------------
    JS = copy.deepcopy(J)
    JS["items"]["P"]["ss"] = 10
    bss = mrp.blok_mrp(JS, "Pegangan laci dengan persediaan pengaman 10", barang=["P"], id_="jati-ss")
    hdp, rrp = ringkas_mrp(HJ, J, ["L"], rows=("POL",), minggu=list(range(1, 9)))
    L_.append(L("m-ss", "Persediaan pengaman dan pesanan terlambat", "Variasi CV Jati Mandiri",
        f"<p>Dua bentuk soal sering menyelip di soal MRP. Pertama ada {mark('persediaan pengaman')}, yaitu stok minimum yang tidak boleh terpakai. Kedua ada pesanan yang menurut hitungan harus dilepas sebelum minggu 1.</p>",
        [
            kartu_soal("Variasi pegangan laci", ["Data sama dengan soal CV Jati Mandiri, tetapi pegangan laci (P) diberi <b>persediaan pengaman 10 unit</b>. Persediaan di tangan 25, waktu tunggu 1 minggu, ukuran lot LFL."],
                 ditanya=["Susun catatan MRP pegangan laci dengan persediaan pengaman tersebut."]),
            bawaan("pengiriman pesanan laci (induk pegangan)", hdp, rrp, kiri=[0, 1]),
            cerita("<b>Persediaan pengaman (safety stock)</b> diperlakukan sebagai kebutuhan tambahan. Kebutuhan neto dihitung supaya persediaan akhir tidak turun di bawah angka itu."),
            rumus(r"NR(t) = GR(t) + SS - OH(t-1) - SR(t) = 60 + 10 - 25 - 0 = 45"),
            bss,
            cerita("Kebutuhan minggu 4 naik dari 35 jadi 45 karena 10 unit harus tetap tersisa. Setelah itu persediaan selalu 10, dan pesanan berikutnya cukup sebesar kebutuhannya."),
            kartu("Pesanan yang jatuh sebelum minggu 1", ul([
                "Kalau minggu dibutuhkan dikurangi waktu tunggu hasilnya 0 atau negatif, pesanan itu <b>terlambat (past due)</b>.",
                "Tulis di kolom tambahan \"Lewat\" atau \"minggu 0\", lalu tulis di jawaban bahwa pesanan harus segera dilepas atau jadwal produksi digeser.",
                "Contohnya, komponen yang dibutuhkan 1.500 unit di minggu 3 dengan waktu tunggu 3 minggu harus dipesan di minggu 0. Kasus lengkapnya ada di babak Bonus, kasus Produk Z dengan V berisi U."])),
            jebak(["Persediaan pengaman tidak dipakai untuk memenuhi kebutuhan. Yang bisa dipakai hanya persediaan di atas pengaman.",
                   "Penerimaan terjadwal berbeda dari pesanan terencana. Penerimaan terjadwal sudah pasti datang, jadi langsung menambah persediaan di minggu itu."]),
        ]))

    # 1.12 ------------------------------------------------------------
    PL = dict(minggu=10, jpi={"X": {i + 1: g for i, g in enumerate(soal.LOT_GR) if g}}, items={"X": dict(nama="Komponen", lt=1, oh=35)})
    PE = copy.deepcopy(PL); PE["items"]["X"]["lot"] = ("eoq", lot["eoq"])
    m_lfl = mrp.blok_mrp(PL, "a. Catatan MRP dengan LFL", id_="lot-lfl")
    m_eoq = mrp.blok_mrp(PE, "b. Catatan MRP dengan EOQ = 73", id_="lot-eoq")
    b_lfl = mrp.blok_dana(PL, {"X": dict(pesan=100, simpan=1)}, judul="a. Biaya LFL per minggu", id_="lot-lfl-b")
    b_eoq = mrp.blok_dana(PE, {"X": dict(pesan=100, simpan=1)}, judul="b. Biaya EOQ per minggu", id_="lot-eoq-b")
    for bb in (b_lfl, b_eoq):
        bb["baris"] = [[r, "Biaya minggu ini" if r == "DN" else l] for r, l in bb["baris"]]
    L_.append(L("m-lot", "Lot sizing, LFL atau EOQ", "Lot sizing satu komponen · butir a sampai c",
        f"<p>Dengan LFL, barang dipesan tepat sebesar kekurangannya, jadi bisa dipesan berkali-kali. Dengan EOQ, barang dipesan dalam jumlah tetap yang lebih besar, jadi lebih jarang memesan tetapi ada sisa yang disimpan. {mark('Lot sizing menimbang biaya pesan yang sering melawan biaya simpan yang menumpuk')}.</p>",
        [
            soal_lot(),
            tabel(["Pola", "Biaya setup", "Biaya simpan"], [["Pesan sering, jumlah kecil (LFL)", "<b>Besar</b>", "Kecil"], ["Pesan jarang, jumlah besar (EOQ)", "Kecil", "<b>Besar</b>"]], judul="Dua biaya yang saling tarik"),
            cerita("<b>Butir a, LFL.</b> Setiap minggu yang kurang dipesan tepat sebesar kekurangannya, dilepas satu minggu sebelumnya. Isi tabel di bawah sel demi sel."),
            m_lfl, b_lfl,
            cerita(f"LFL memesan <b>7 kali</b> dan persediaan selalu 0, jadi total biayanya 7 × $100 + 0 = <b>$700</b>."),
            cerita("<b>Butir b, EOQ.</b> Rumus EOQ memakai data tahunan. Kebutuhan dan biaya simpan per minggu diubah dulu ke per tahun dengan dikali 52."),
            rumus(r"\begin{aligned} \text{1. Rata-rata kebutuhan} \quad \bar d &= \frac{35+30+40+0+10+40+30+0+30+55}{10} = \frac{270}{10} = 27 \text{ per minggu} \\ \text{2. Kebutuhan tahunan} \quad D &= 27 \times 52 = 1.404 \\ \text{3. Biaya simpan tahunan} \quad H &= 1 \times 52 = 52 \\ \text{4. EOQ} \quad &= \sqrt{\frac{2DS}{H}} = \sqrt{\frac{2 \times 1.404 \times 100}{52}} = \sqrt{5.400} = 73{,}48 \\ \text{5. Dibulatkan} \quad Q &= 73 \text{ unit} \end{aligned} \tag{5.7}", "Langkah menghitung EOQ",
                  [[r"\bar d", "rata-rata kebutuhan per minggu"], ["D", "kebutuhan per tahun"], ["S", "biaya setup per pesanan ($100)"], ["H", "biaya simpan per unit per tahun"]]),
            cerita("Setiap kali persediaan tidak cukup, yang dipesan <b>73 unit</b>, berapa pun kekurangannya. Sisa lot masuk persediaan dan dipakai minggu-minggu berikutnya, sampai kurang lagi."),
            m_eoq, b_eoq,
            rumus(r"\begin{aligned} TC &= \text{jumlah pesanan} \times S + \textstyle\sum OH(t) \times h \\ TC_{LFL} &= 7 \times 100 + 0 \times 1 = \$700 \\ TC_{EOQ} &= 4 \times 100 + 375 \times 1 = \$775 \end{aligned} \tag{5.8}", "Butir c. Total biaya"),
            catat("<p class='j'><b>LFL lebih murah ($700 dibanding $775).</b> EOQ menghemat biaya setup $300 karena hanya 4 kali memesan, tetapi menambah biaya simpan $375 karena sisa lot menumpuk. Kebutuhan komponen ini tidak rata (ada minggu 0 dan minggu 55), padahal EOQ mengandaikan kebutuhan rata.</p>", "Kalimat jawaban butir c"),
            jebak(["Biaya simpan memakai <b>jumlah persediaan akhir semua minggu</b> (375), bukan Q/2 seperti di rumus biaya EOQ biasa. Kolom Awal tidak ikut dijumlah.",
                   "Data mingguan harus diubah ke tahunan sebelum masuk rumus EOQ, atau keduanya dibiarkan mingguan. Jangan dicampur.",
                   "Dengan EOQ, yang diterima selalu 73 walaupun kekurangannya hanya 4."]),
            latihan([("Berapa jumlah persediaan akhir EOQ dari minggu 1 sampai 10?", 375, 0.5, "0+43+3+3+66+26+69+69+39+57 = 375.", "unit"),
                     ("Kalau biaya setup naik jadi $150, berapa EOQ (dibulatkan)?", 90, 0.5, "√(2 × 1.404 × 150 / 52) = √8.100 = 90.", "unit")]),
        ]))

    # 1.13 ------------------------------------------------------------
    L_.append(L("m-erp", "Dinamika MRP, MRP II, dan ERP", "Teori yang bisa keluar sebagai soal uraian",
        f"<p>Rencana MRP {mark('tidak pernah selesai sekali jalan')}. Pesanan bertambah, pemasok terlambat, catatan stok salah, dan tiap perubahan membuat seluruh tabel dihitung ulang.</p>",
        [
            tabel(["Konsep", "Artinya", "Contoh"], [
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

    # 1.14 ------------------------------------------------------------
    L_.append(L("m-kertas", "Urutan kerja soal MRP di kertas", "Template untuk semua soal MRP",
        f"<p>Soal MRP bernilai 40 sampai 50 dari 100 dan dikerjakan di kertas dalam waktu terbatas. {mark('Urutan yang tetap membuat tidak ada barang yang terlewat')}.</p>",
        [
            kartu("Urutan menulis jawaban", ol([
                "Tulis struktur produk dengan label level. Tandai barang yang muncul di dua tempat dan tentukan kode levelnya.",
                "Buat tabel data ringkas, yaitu kode, waktu tunggu, persediaan, penerimaan terjadwal, pengaman, dan ukuran lot.",
                "Gambar kerangka catatan MRP untuk semua barang sekaligus, urut kode level. Kolom Awal dan minggu 1 sampai minggu terakhir.",
                "Isi barang level 0 dari pesanan. Kerjakan per minggu, yaitu bruto, neto, penerimaan, pengiriman, lalu persediaan.",
                "Turunkan ke level berikutnya. Kebutuhan bruto komponen = jumlah per induk × pengiriman pesanan induk di minggu yang sama.",
                "Untuk barang dengan dua induk, jumlahkan semua kebutuhan dari semua induk sebelum mengurangi persediaan.",
                "Kalau ada soal dana, tulis baris harga, biaya pesan, biaya simpan, dan dana tepat di bawah catatan MRP barang itu, lalu jumlahkan per minggu.",
                "Tulis kalimat jawaban dengan minggu dan jumlah, termasuk pesanan yang terlambat kalau ada.",
            ])),
            rangkum([
                "Kebutuhan neto = bruto + pengaman − persediaan minggu lalu − penerimaan terjadwal, minimal 0.",
                "Persediaan akhir = persediaan minggu lalu + penerimaan terjadwal + penerimaan terencana − bruto.",
                "Pengiriman pesanan = penerimaan digeser mundur sejauh waktu tunggu. Hasil ≤ 0 berarti terlambat.",
                "Kelipatan lot dibulatkan ke atas, sisanya masuk persediaan. EOQ selalu memesan satu lot penuh.",
                "Dana mengikuti soal, kalau soal diam harga dibayar saat pesan.",
            ], "Rangkuman babak MRP"),
        ]))
    return dict(judul="CPMK5 · Rencana kebutuhan bahan", nomor="1", langkah=L_)
