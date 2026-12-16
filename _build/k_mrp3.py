"""Babak MRP versi materi baru: kit Awesome, lot sizing LFL EOQ POQ, MRP II, kapasitas, ERP, latihan SP."""
import math
from k_umum import *
import mrp, data_ppt as D

LT = {"A": 1, "B": 2, "C": 1, "D": 1, "E": 2, "F": 3, "G": 2}
OH = {"A": 10, "B": 15, "C": 20, "D": 10, "E": 10, "F": 5, "G": 0}
LLC = {"A": 0, "B": 1, "C": 1, "E": 2, "F": 2, "D": 3, "G": 3}


def sel(r, c):
    return f"{r},{c}"


# ---------------- soal ----------------
def soal_awesome(fokus):
    dit = ["Gambarkan struktur produk kit Awesome dan tentukan kode level terendah (low-level code) tiap barang.",
           "Hitung jumlah setiap barang yang dibutuhkan untuk pesanan 50 kit, tanpa memperhatikan waktu dan persediaan.",
           "Susun rencana kebutuhan bruto, yaitu kapan tiap barang dibutuhkan dan kapan pesanannya dilepas, dengan anggapan tidak ada persediaan.",
           "Susun rencana kebutuhan neto dengan ukuran lot LFL memakai data persediaan di tangan, lalu tuliskan jadwal pengiriman pesanan semua barang."]
    dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
    return kartu_soal("Speaker Kits, kit Awesome",
        ["Speaker Kits, Inc. merakit kit speaker kelas atas bernama Awesome (A). Satu kit A berisi <b>2 komponen B dan 3 komponen C</b>. "
         "Setiap B terdiri atas <b>2 D dan 2 E</b>. Setiap C terdiri atas <b>2 F dan 2 E</b>. Setiap F terdiri atas <b>2 D dan 1 G</b>.",
         "Perusahaan harus memenuhi pesanan <b>50 kit A di minggu 8</b>. Waktu tunggu dan persediaan di tangan tiap barang diberikan di tabel."],
        tabel=[("Data barang", ["Barang", "A", "B", "C", "D", "E", "F", "G"],
                [["Waktu tunggu (minggu)"] + [LT[k] for k in "ABCDEFG"], ["Persediaan di tangan (butir 4)"] + [OH[k] for k in "ABCDEFG"]])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def soal_lot(fokus):
    dit = ["Susun rencana pesanan dengan teknik lot for lot (LFL) dan hitung total biaya 10 minggu.",
           "Hitung EOQ (Q*) dari data tersebut, susun rencana pesanan dengan ukuran lot EOQ, dan hitung total biayanya.",
           "Hitung interval POQ dari EOQ, susun rencana pesanan dengan teknik POQ, dan hitung total biayanya.",
           "Bandingkan ketiga teknik. Mana yang paling murah dan kapan masing-masing cocok dipakai?"]
    dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
    return kartu_soal("Lot sizing komponen B",
        ["Komponen B punya kebutuhan bruto 10 minggu seperti tabel di bawah. <b>Persediaan awal 35 unit</b>, <b>waktu tunggu 1 minggu</b>, "
         "<b>biaya setup S = $100 setiap kali memesan</b>, dan <b>biaya simpan H = $1 per unit per minggu</b>. Biaya simpan dikenakan pada persediaan akhir tiap minggu. Tidak ada penerimaan terjadwal."],
        tabel=[("Kebutuhan bruto", ["Minggu"] + [str(i) for i in range(1, 11)], [["Kebutuhan bruto"] + D.LOT_GR])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def soal_alpha(fokus):
    dit = ["Tentukan kode level terendah setiap barang dan jumlah setiap komponen untuk 10 unit Alpha.",
           "Dengan data waktu tunggu dan persediaan, susun rencana kebutuhan neto (LFL) untuk MPS yang diberikan."]
    dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
    return kartu_soal("Produk Alpha",
        ["Satu unit Alpha dirakit dari <b>1 B dan 1 C</b>. Satu B dirakit dari <b>2 D dan 2 C</b>. Satu C dirakit dari <b>1 E dan 1 F</b>.",
         "Jadwal induk produksi (MPS) Alpha adalah <b>50 unit di minggu 8, 50 unit di minggu 11, dan 100 unit di minggu 13</b>. Semua barang memakai ukuran lot LFL dan tidak ada penerimaan terjadwal."],
        tabel=[("Data barang (butir 2)", ["Barang", "Alpha", "B", "C", "D", "E", "F"],
                [["Waktu tunggu (minggu)", 1, 2, 3, 1, 1, 1], ["Persediaan di tangan", 10, 20, 0, 100, 10, 50]])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def soal_hip(fokus):
    dit = ["Hitung biaya 10 minggu dengan teknik lot for lot.",
           "Hitung biaya 10 minggu dengan teknik EOQ.",
           "Hitung biaya 10 minggu dengan teknik POQ.",
           "Teknik mana yang paling murah?"]
    dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
    gr = [D.HIP_GR.get(t, 0) or "" for t in range(1, 11)]
    return kartu_soal("Hip Replacements, sendi pinggul",
        ["Hip Replacements, Inc. punya kebutuhan bruto sendi pinggul seperti tabel di bawah. <b>Biaya setup S = $50</b>, <b>biaya simpan H = $2 per unit per minggu</b>, <b>persediaan awal 0</b>, dan <b>waktu tunggu 1 minggu</b>."],
        tabel=[("Kebutuhan bruto", ["Minggu"] + [str(i) for i in range(1, 11)], [["Kebutuhan bruto"] + gr])],
        ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")


def biaya_lot(P, kode, S, Hh):
    R = mrp.hitung(P)
    h = R["H"][kode]
    n = sum(1 for x in h["POR"] if x)
    sim = sum(h["OH"][1:])
    return dict(n=n, sim=sim, setup=n * S, hold=sim * Hh, total=n * S + sim * Hh, h=h)


# ---------------- babak ----------------
def langkah():
    out = {}

    # ===== 1. garis besar MRP =====
    out["n-mrp-peta"] = L("n-mrp-peta", "Garis besar MRP dan arah menjawab teori", "Permintaan dependen, lima input, MPS, jenis BOM",
        f"<p>MRP (material requirements planning) lahir dari satu pengamatan sederhana. {mark('Begitu jadwal produk akhir diketahui, jumlah setiap komponennya bisa dihitung sampai baut terakhir')}. Halaman ini memberi gambaran besar dan kerangka kalimat untuk soal uraian, hitungannya dimulai di langkah berikutnya.</p>",
        [
            cerita("Contohnya Wheeled Coach di Florida, pembuat ambulans terbesar di dunia. Perusahaan ini merakit <b>12 desain utama</b> dan hampir semua ambulansnya dipesan khusus. Ada <b>18.000 jenis barang persediaan</b>, 6.000 dibuat sendiri dan 12.000 dibeli. Dengan BOM yang rapi, kontrol persediaan yang ketat, dan sistem MRP, persediaannya turun <b>lebih dari 30% dalam dua tahun</b>. Jadwal induk 14 hari terdekat dibekukan supaya lantai produksi tidak terus berubah rencana.",
                   f"Kuncinya ada di istilah {mark('permintaan dependen')}. Permintaan satu barang bergantung pada permintaan barang lain. Permintaan ambulans datang dari pasar (independen), sedangkan permintaan rangka, roda, dan baut ambulans tinggal dihitung dari jadwal ambulans itu."),
            ubin([
                ("Rencana agregat", "S&OP", "<p>Rencana per keluarga produk untuk beberapa bulan, misalnya amplifier 1.500 unit di Januari dan 1.200 unit di Februari. Masih kasar, belum per tipe.</p>"),
                ("MPS", "jadwal induk produksi", "<p>Rencana agregat dipecah menjadi produk spesifik per minggu, yaitu apa yang dibuat dan kapan. Kalau MPS ternyata tidak layak, MPS diubah dulu sebelum lanjut.</p>"),
                ("MRP", "rencana kebutuhan bahan", "<p>MPS diledakkan lewat BOM, dikurangi persediaan dan penerimaan terjadwal, lalu dimundurkan sebesar waktu tunggu. Hasilnya jadwal pesan setiap komponen.</p>"),
                ("Jadwal dan eksekusi", "lantai produksi", "<p>Pesanan dilepas ke pemasok dan ke lantai produksi sesuai jadwal MRP.</p>"),
            ], "Alur perencanaan, klik tiap kotak", "rantai", bawah="Kalau satu tahap tidak layak, rencana di atasnya yang direvisi."),
            cs(ubin([
                ("MPS", "apa dan kapan", "<p>Jadwal induk produksi. Isinya produk akhir apa yang dibuat dan di minggu berapa. Di kit Awesome, MPS-nya 50 kit di minggu 8.</p>"),
                ("BOM", "bahan apa dan berapa", "<p>Bill of material, daftar komponen beserta jumlahnya untuk membuat satu unit induk. Barang di atas disebut induk (parent), barang di bawah disebut komponen (child). Level paling atas adalah level 0.</p>"),
                ("Persediaan", "apa yang ada", "<p>Persediaan di tangan tiap barang. Akurasi catatan persediaan harus <b>di atas 99%</b> karena MRP percaya penuh pada angka ini.</p>"),
                ("Pesanan terbuka", "apa yang sedang datang", "<p>Purchase order yang sudah dilepas tetapi barangnya belum tiba, beserta tanggal datangnya. Di tabel MRP masuk ke baris penerimaan terjadwal (SR).</p>"),
                ("Waktu tunggu", "berapa lama", "<p>Lead time. Untuk barang dibuat sendiri, jumlah waktu pindah, setup, proses, menunggu, dan antre. Untuk barang dibeli, waktu dari kebutuhan disadari sampai barang siap dipakai.</p>"),
            ], "Lima input MRP", "grid"), "K"),
            pr(tabel(["Bulan", "Rencana agregat amplifier", "MPS per minggu (240 W, 150 W, 75 W)", "Cek"], [
                ["Januari", "1.500", "100 + 100 (240 W), 500 + 500 (150 W), 300 (75 W)", "100 + 100 + 500 + 500 + 300 = 1.500"],
                ["Februari", "1.200", "100 + 100 (240 W), 450 + 450 (150 W), 100 (75 W)", "100 + 100 + 450 + 450 + 100 = 1.200"]],
                judul="MPS memecah rencana agregat menjadi produk spesifik", kiri=[2]), "O"),
            pr(tabel(["Lingkungan produksi", "MPS dinyatakan dalam", "Contoh"], [
                ["Make-to-order (job shop)", "Pesanan pelanggan", "Percetakan, restoran fine dining"],
                ["Assemble-to-order (repetitif)", "Modul", "Sepeda motor, televisi, makanan cepat saji"],
                ["Stock-to-forecast (kontinu)", "Produk akhir", "Baja, bir, roti, kertas"]],
                judul="Tiga cara menyatakan MPS", kiri=[0]), "O"),
            pr(ubin([
                ("Modular bill", "per modul", "<p>BOM disusun per subrakitan atau opsi utama. Contohnya 40 modul bisa dikombinasi menjadi 138.000 produk akhir, jadi MPS cukup dibuat untuk modulnya.</p>"),
                ("Planning bill (kit)", "induk buatan", "<p>Induk semu yang mengelompokkan subrakitan atau barang murah (ring, pin) supaya dikeluarkan sebagai satu kit.</p>"),
                ("Phantom bill", "subrakitan sementara", "<p>Subrakitan yang hanya ada sebentar dan langsung masuk ke rakitan lain. Tidak pernah disimpan, waktu tunggunya 0.</p>"),
                ("Low-level coding", "kode level terendah", "<p>Barang yang muncul di beberapa level diberi kode di level <b>terendah</b> tempat ia muncul, supaya kebutuhannya dihitung sekali sesudah semua induknya selesai. Di kit Awesome, D muncul di level 2 dan level 3, jadi kodenya level 3.</p>"),
            ], "Jenis BOM", "grid", awal=3), "O"),
            pr(tabel(["Manfaat MRP"], [["Respons lebih baik terhadap pesanan pelanggan"], ["Jadwal lebih dipatuhi"], ["Respons lebih cepat terhadap perubahan pasar"],
                                     ["Perencanaan ulang cepat dan akurat"], ["Fasilitas dan tenaga kerja dipakai lebih baik"], ["Produktivitas dan ROI naik"],
                                     ["Persediaan turun, modal dan ruang gudang lebih lega"]], judul="Manfaat MRP", kiri=[0]), "O"),
            cs(kerangka("Apa itu MRP dan mengapa dipakai", [
                "Definisi. MRP adalah teknik perencanaan untuk barang berpermintaan dependen yang memakai MPS, BOM, data persediaan, penerimaan terjadwal, dan waktu tunggu.",
                "Alasan. Permintaan komponen bergantung pada produk akhir, jadi tidak perlu diramal. Cukup dihitung dari jadwal produk akhir.",
                "Cara kerja. Ledakkan BOM, kurangi persediaan, mundurkan sebesar waktu tunggu. Pengiriman pesanan induk menjadi kebutuhan bruto komponennya.",
                "Manfaat. Sebutkan dua atau tiga manfaat, lalu satu contoh angka (Wheeled Coach, persediaan turun lebih dari 30%).",
                "Penutup. Kaitkan dengan kasus di soal, misalnya komponen mana yang paling kritis karena waktu tunggunya panjang."],
                "MRP adalah teknik perencanaan kebutuhan bahan untuk barang yang permintaannya dependen, yaitu bergantung pada produk akhir. Inputnya jadwal induk produksi, BOM, persediaan di tangan, penerimaan terjadwal, dan waktu tunggu. Kebutuhan komponen tidak perlu diramal karena dapat dihitung langsung dari jadwal produk akhir. Struktur produk diledakkan, dikurangi persediaan, lalu dimundurkan sebesar waktu tunggu sehingga diperoleh jadwal pemesanan setiap komponen. Dengan cara ini perusahaan memesan bahan tepat jumlah dan tepat waktu, persediaan turun, dan jadwal lebih dipatuhi. Wheeled Coach misalnya menurunkan persediaan lebih dari 30% dalam dua tahun setelah menerapkan MRP."), "K"),
        ], p="P")

    # ===== 2. kit Awesome, struktur dan ledakan =====
    P0 = D.awesome(oh=False)
    jml = {"B": 100, "C": 150, "E": 500, "F": 300, "D": 800, "G": 300}
    rows = [["B", "2 × A", "", ""], ["C", "3 × A", "", ""], ["E", "2 × B + 2 × C", "", ""], ["F", "2 × C", "", ""], ["D", "2 × B + 2 × F", "", ""], ["G", "1 × F", "", ""]]
    hit = {"B": ("(2)(50)", []), "C": ("(3)(50)", []), "E": ("(2)(100) + (2)(150)", ["0,3", "1,3"]), "F": ("(2)(150)", ["1,3"]),
           "D": ("(2)(100) + (2)(300)", ["0,3", "3,3"]), "G": ("(1)(300)", ["3,3"])}
    alasan = {"B": "Setiap kit butuh 2 B, pesanannya 50 kit.", "C": "Setiap kit butuh 3 C.",
              "E": "E dipakai di dua tempat. Setiap B butuh 2 E dan setiap C butuh 2 E, jadi keduanya dijumlah. C harus sudah dihitung sebelum E.",
              "F": "Setiap C butuh 2 F.", "D": "D juga dipakai di dua tempat, di bawah B dan di bawah F. F harus sudah dihitung dulu.",
              "G": "Setiap F butuh 1 G."}
    lk = []
    for i, k in enumerate("BCEFDG"):
        lk.append(dict(judul=f"Komponen {k}", isi={sel(i, 2): hit[k][0], sel(i, 3): f"<b>{rb(jml[k])}</b>"}, src=hit[k][1],
                       ket=f"{alasan[k]} Jumlah {k} = {hit[k][0]} = <b>{rb(jml[k])}</b>."))
    out["n-awesome1"] = L("n-awesome1", "Kit Awesome, struktur produk dan ledakan kebutuhan", "Kasus kit Awesome · butir 1 dan 2",
        f"<p>Sebelum bicara waktu, jumlahnya dulu. {mark('Jumlah komponen = unit per induk × jumlah induk, dihitung dari atas ke bawah')}, dan barang yang muncul di dua tempat dijumlah.</p>",
        [
            soal_awesome([1, 2]),
            pohon(P0, judul="Butir 1. Struktur produk kit Awesome", llc=LLC,
                  cat=f"D muncul di bawah B (level 2) dan di bawah F (level 3). {mark('D diberi kode level 3')}, level terendah tempat ia muncul. E muncul di level 2 di bawah B maupun C, jadi kodenya level 2."),
            cs(tabel(["Barang", "A", "B", "C", "E", "F", "D", "G"], [["Kode level terendah", 0, 1, 1, 2, 2, 3, 3]], judul="Kode level terendah (low-level code)"), "O"),
            tahap("aw-ledak", ["Barang", "Aturan", "Hitung", "Jumlah untuk 50 kit"], rows, lk, judul="Butir 2. Ledakan kebutuhan untuk 50 kit"),
            jebak(["Urutan hitung mengikuti kode level. C harus selesai sebelum E dan F, F harus selesai sebelum D dan G.",
                   "Barang yang dipakai di dua induk dijumlah. E = 200 dari B ditambah 300 dari C, bukan salah satunya."]),
            latihan([("Misalkan tersedia 100 F di gudang. Berapa D yang dibutuhkan untuk 50 kit?", 600, 0.5,
                      "F yang perlu dibuat tinggal 300 − 100 = 200. D = 2 × 100 (dari B) + 2 × 200 (dari F) = 600.", "unit"),
                     ("Dengan kondisi yang sama (100 F tersedia), berapa G yang dibutuhkan?", 200, 0.5, "G = 1 × 200 F = 200.", "unit")]),
            dibawa("jumlah tiap barang", ["Barang", "A", "B", "C", "E", "F", "D", "G"], [["Jumlah", 50] + [mark(rb(jml[k])) for k in "BCEFDG"]]),
        ], p="P")

    # ===== 3. rencana bruto =====
    Rb = mrp.hitung(P0, bruto=True)
    out["n-awesome2"] = L("n-awesome2", "Kit Awesome, rencana kebutuhan bruto", "Kasus kit Awesome · butir 3",
        f"<p>Struktur produk direbahkan ke samping, lalu tiap barang digeser mundur sebesar waktu tunggunya. {mark('Tanggal pesan = tanggal dibutuhkan − waktu tunggu')}. Rencana bruto menganggap gudang kosong.</p>",
        [
            soal_awesome([3]),
            bawaan("jumlah dan waktu tunggu", ["Barang", "A", "B", "C", "E", "F", "D", "G"],
                   [["Jumlah", 50] + [rb(jml[k]) for k in "BCEFDG"], ["Waktu tunggu", 1, 2, 1, 2, 3, 1, 2]]),
            tabel(["Urutan", "Barang", "Dibutuhkan", "Dilepas"], [
                [1, "A", "50 di minggu 8", "LT 1, minggu 7"],
                [2, "B dan C", "B = 2 × 50 = 100 dan C = 3 × 50 = 150, di minggu 7", "B (LT 2) minggu 5, C (LT 1) minggu 6"],
                [3, "E", "2 × 100 = 200 di minggu 5 (untuk B), 2 × 150 = 300 di minggu 6 (untuk C)", "LT 2, minggu 3 dan 4"],
                [4, "F", "2 × 150 = 300 di minggu 6", "LT 3, minggu 3"],
                [5, "D", "2 × 300 = 600 di minggu 3 (untuk F), 2 × 100 = 200 di minggu 5 (untuk B)", "LT 1, minggu 2 dan 4"],
                [6, "G", "1 × 300 = 300 di minggu 3", "LT 2, minggu 1"]], judul="Urutan kerja rencana bruto", kiri=[2, 3]),
            mrp.blok_mrp(P0, "Butir 3. Rencana kebutuhan bruto kit Awesome", bruto=True, id_="aw-bruto",
                         cat="Batang waktu tiap barang dimulai di minggu pesanan dilepas dan berakhir di minggu barang dibutuhkan induknya."),
            cs(catat("<p class='j'>Komponen dibutuhkan di minggu <b>pesanan induknya dilepas</b>, bukan di minggu induknya selesai. Pesanan dilepas = minggu dibutuhkan − waktu tunggu.</p>", "Aturan kunci rencana bruto"), "K"),
            latihan([("Di minggu berapa G harus dipesan?", 1, 0.1, "F dilepas minggu 3, jadi G dibutuhkan minggu 3. Waktu tunggu G 2 minggu, pesan di minggu 1.", ""),
                     ("Berapa total D yang dipesan di rencana bruto?", 800, 0.5, "600 di minggu 2 dan 200 di minggu 4, jumlahnya 800, sama dengan hasil ledakan.", "unit")]),
        ], p="P")

    # ===== 4. rencana neto =====
    Pn = D.awesome()
    Rn = mrp.hitung(Pn)
    Hn = Rn["H"]
    tot_n = {k: sum(Hn[k]["POL"].values()) for k in Hn}
    out["n-awesome3"] = L("n-awesome3", "Kit Awesome, rencana kebutuhan neto (LFL)", "Kasus kit Awesome · butir 4",
        f"<p>Sekarang gudang tidak kosong. {mark('Persediaan induk ikut mengurangi kebutuhan semua komponen di bawahnya')}. Ada 20 A di gudang berarti 40 B yang ikut tersimpan di dalamnya.</p>",
        [
            soal_awesome([4]),
            cs(tabel(["Baris (singkatan)", "Isinya"], [
                ["Kebutuhan bruto (GR, gross requirements)", "Total kebutuhan minggu t, dari MPS atau dari pengiriman pesanan induk × unit per induk"],
                ["Penerimaan terjadwal (SR, scheduled receipts)", "Pesanan yang sudah dilepas dan tiba di minggu t"],
                ["Persediaan di tangan (POH, projected on hand)", "Persediaan akhir minggu t"],
                ["Kebutuhan neto (NR, net requirements)", "Kekurangan sesudah memakai persediaan dan penerimaan terjadwal"],
                ["Penerimaan pesanan terencana (PORec)", "Jumlah yang direncanakan tiba di minggu t. Dengan LFL sama dengan kebutuhan neto"],
                ["Pengiriman pesanan terencana (PORel)", "Kapan pesanan dilepas, yaitu penerimaan dimundurkan sebesar waktu tunggu"]],
                judul="Anatomi catatan MRP", kiri=[0, 1]), "K"),
            cs(rumus(r"\begin{aligned} NR_t &= \max\{0,\; GR_t + SS - POH_{t-1} - SR_t\} \\ POH_t &= POH_{t-1} + SR_t + PORec_t - GR_t \\ PORel_{t-LT} &= PORec_t \\ GR^{\text{komponen}}_t &= q \times PORel^{\text{induk}}_t \end{aligned}",
                     "Dipakai untuk mengisi catatan MRP baris demi baris", [("NR_t", r"\text{kebutuhan neto minggu } t"), ("GR_t", r"\text{kebutuhan bruto}"), ("SS", r"\text{persediaan pengaman, 0 kalau tidak ada}"),
                                                                            ("POH_t", r"\text{persediaan akhir minggu } t"), ("SR_t", r"\text{penerimaan terjadwal}"), ("PORec_t", r"\text{penerimaan pesanan terencana}"),
                                                                            ("PORel", r"\text{pengiriman pesanan terencana}"), ("q", r"\text{unit komponen per satu induk}")]), "K"),
            mrp.blok_mrp(Pn, "Butir 4. Catatan MRP kit Awesome (LFL)", id_="aw-neto",
                         cat="Urutan pengisian mengikuti kode level 0, 1, 2, 3. Persediaan dipakai di minggu pertama ia dibutuhkan, sesudah itu persediaannya 0."),
            tabel(["Barang"] + [f"Minggu {t}" for t in range(1, 9)] + ["Total neto", "Total bruto"],
                  [[k] + [rb(Hn[k]["POL"].get(t, 0)) if Hn[k]["POL"].get(t) else "" for t in range(1, 9)] + [mark(rb(tot_n[k])) if k == "D" else rb(tot_n[k]), rb({**jml, 'A': 50}[k])] for k in "ABCEFDG"],
                  judul="Hasil butir 4. Jadwal pengiriman pesanan", sorot=[5]),
            cs(catat(f"<p class='j'>D yang dipesan hanya <b>{rb(tot_n['D'])}</b>, padahal rencana bruto butuh 800. Persediaan A, B, C, dan F di atasnya ikut memotong kebutuhan D. Inilah alasan rencana neto dihitung level demi level dari atas.</p>", "Kalimat siap tulis"), "O"),
            jebak(["Persediaan induk harus dipakai dulu sebelum menghitung komponen. Kalau langsung pakai ledakan 800 D lalu dikurangi 10, hasilnya salah.",
                   "Persediaan E yang 10 hanya terpakai sekali, di minggu 5. Kebutuhan minggu 6 sudah tidak punya persediaan lagi."]),
            latihan([("Misalkan persediaan F 95, bukan 5. Berapa kebutuhan neto F?", 105, 0.5, "Kebutuhan bruto F tetap 200 di minggu 6. Neto = 200 − 95 = 105.", "unit"),
                     ("Dengan persediaan F 95, berapa G yang dipesan di minggu 1?", 105, 0.5, "G = 1 × 105 = 105.", "unit")]),
        ], p="P")

    # ===== 5. sumber gabungan =====
    gr_rows = [["Kebutuhan bruto B", "10", "40 + 10 = 50", "40", "", "50", "20", "", "15 + 30 = 45"]]
    out["n-gabung"] = L("n-gabung", "Sumber permintaan gabungan, allocated items, dan persediaan pengaman", "Variasi yang membuat kebutuhan bruto berubah",
        f"<p>Satu komponen bisa dipakai beberapa produk sekaligus, dan bisa juga dijual langsung sebagai suku cadang. {mark('Kebutuhan bruto adalah jumlah semua sumber, masing-masing digeser sesuai waktu tunggu induknya')}.</p>",
        [
            kartu_soal("Komponen B untuk dua produk dan suku cadang", [
                "Komponen B dipakai di produk A (<b>1 B per A, waktu tunggu A 4 minggu</b>) dan produk S (<b>1 B per S, waktu tunggu S 6 minggu</b>). Selain itu, <b>10 B dijual langsung sebagai suku cadang di minggu 1 dan minggu 2</b>.",
                "Kebutuhan A dan S sudah digeser sesuai waktu tunggu masing-masing, lalu dijumlah dengan penjualan suku cadang. Hasilnya tabel di bawah."],
                tabel=[("Kebutuhan bruto B setelah digabung", ["Minggu", "1", "2", "3", "4", "5", "6", "7", "8"], gr_rows)],
                ditanya=["Jelaskan dari mana angka di tiap minggu berasal.", "Apa pengaruh allocated items dan persediaan pengaman terhadap catatan MRP?"]),
            ubin([
                ("Produk A", "1 B per A, LT 4", "<p>Kebutuhan A di minggu t menjadi kebutuhan B di minggu t − 4 karena B harus ada saat A mulai dirakit.</p>"),
                ("Produk S", "1 B per S, LT 6", "<p>Kebutuhan S di minggu t menjadi kebutuhan B di minggu t − 6.</p>"),
                ("Suku cadang", "10 di minggu 1 dan 2", "<p>Dijual langsung, tidak perlu digeser. Itulah angka 10 di minggu 1 dan tambahan 10 di minggu 2.</p>"),
            ], "Tiga sumber kebutuhan B", "rantai"),
            cs(kartu("Allocated items", "<p class='j'>Unit yang sudah dialokasikan untuk produksi mendatang tetapi belum dikeluarkan dari gudang. Unit ini <b>menambah kebutuhan</b>. Contohnya kebutuhan bruto 80 dengan 10 unit teralokasi menjadi 90. Cara lain yang setara adalah mengurangi persediaan di tangan sebesar unit teralokasi.</p>"), "O"),
            cs(kartu("Persediaan pengaman (safety stock)", "<p class='j'>Penyangga untuk BOM, catatan persediaan, dan waktu tunggu yang tidak sempurna. Sebaiknya seminimal mungkin. Kalau dipakai, masukkan ke logika MRP di level produk akhir, modul, atau barang beli. Di tabel, kebutuhan neto = kebutuhan bruto + persediaan pengaman − persediaan minggu lalu − penerimaan terjadwal sehingga persediaan akhir tidak pernah turun di bawah angka pengaman.</p>"), "K"),
            latihan([("Kebutuhan bruto suatu komponen 120 dan ada 15 unit teralokasi. Berapa kebutuhan yang dipakai di MRP?", 135, 0.5, "Unit teralokasi menambah kebutuhan, 120 + 15 = 135.", "unit")]),
        ], p="P")

    # ===== 6-9. lot sizing =====
    Pl = D.lot_b(("lfl",)); Pe = None
    dbar = sum(D.LOT_GR) / 10
    Dy = dbar * 52; Hy = 52
    q_raw = math.sqrt(2 * Dy * 100 / Hy); q = round(q_raw)
    Pe = D.lot_b(("eoq", q))
    poq_raw = q / dbar; poq = round(poq_raw)
    Pp = D.lot_b(("poq", poq))
    bl = {"LFL": biaya_lot(Pl, "B", 100, 1), "EOQ": biaya_lot(Pe, "B", 100, 1), "POQ": biaya_lot(Pp, "B", 100, 1)}
    biaya = {"B": dict(pesan=100, simpan=1)}

    def ringkas_biaya(nm):
        b = bl[nm]
        return tabel(["Teknik", "Setup", "Simpan", "Total"], [[nm, f"{b['n']} × $100 = {usd(b['setup'])}", f"{rb(b['sim'])} × $1 = {usd(b['hold'])}", mark(usd(b['total']))]], judul=f"Total biaya 10 minggu, {nm}")

    out["n-lot1"] = L("n-lot1", "Lot sizing 1, lot for lot", "Kasus komponen B · butir 1",
        f"<p>Kebutuhan neto memberi tahu apa yang kurang. Keputusan lot sizing menentukan berapa yang dipesan dan kapan. {mark('LFL memesan tepat sebesar kebutuhan neto tiap minggu')}, jadi tidak ada sisa persediaan tetapi setup terjadi berkali-kali.</p>",
        [
            soal_lot([1]),
            ubin([("Lot for lot (LFL)", "pesan persis kebutuhan", "<p>Pesan tepat sebesar kebutuhan neto tiap minggu. Biaya simpan 0, setup sering.</p>"),
                  ("EOQ", "jumlah tetap Q*", "<p>Setiap kali kurang, pesan satu lot Q* dari model EOQ. Sisa masuk persediaan.</p>"),
                  ("POQ", "pesan tiap P minggu", "<p>Satu pesanan menutup kebutuhan P minggu sekaligus. Interval P = EOQ ÷ rata-rata kebutuhan per minggu.</p>"),
                  ("Teknik lain", "untuk dikenal saja", "<p>Part period balancing, least unit cost, Silver-Meal, dan Wagner-Whitin. Tidak dihitung di materi ini.</p>")],
                 "Empat pilihan teknik lot sizing", "grid"),
            mrp.blok_mrp(Pl, "Butir 1. Catatan MRP komponen B dengan LFL", id_="lot3-lfl"),
            mrp.blok_dana(Pl, biaya, judul="Butir 1. Biaya LFL per minggu ($)", id_="lot3-lfl-b",
                          cat="Biaya pesan $100 setiap minggu ada pesanan dilepas. Biaya simpan $1 × persediaan akhir minggu, dan dengan LFL persediaannya selalu 0."),
            ringkas_biaya("LFL"),
            dibawa("biaya LFL", ["Teknik", "Total 10 minggu"], [["LFL", mark(usd(bl['LFL']['total']))]]),
        ], p="P")

    eoq_lk = [dict(judul="Rata-rata per minggu", isi={"0,2": f"270 ÷ 10 = <b>{rb(dbar)}</b>"}, src=[], ket="Total kebutuhan 10 minggu 270 unit, dibagi 10 minggu."),
              dict(judul="Permintaan tahunan", isi={"1,2": f"{rb(dbar)} × 52 = <b>{rb(Dy)}</b>"}, src=["0,2"], ket="Model EOQ memakai satuan tahunan, jadi rata-rata mingguan dikali 52."),
              dict(judul="Biaya setup", isi={"2,2": "<b>$100</b>"}, src=[], ket="Biaya setup per pesanan, langsung dari soal."),
              dict(judul="Biaya simpan tahunan", isi={"3,2": "$1 × 52 = <b>$52</b>"}, src=[], ket="Biaya simpan $1 per unit per minggu menjadi $52 per unit per tahun. Satuan D dan H harus sama."),
              dict(judul="Q*", isi={"4,2": f"√(2 × {rb(Dy)} × 100 ÷ 52) = √{rb(round(q_raw**2))} = {rb(round(q_raw, 2))} ≈ <b>{q}</b>"}, src=["1,2", "2,2", "3,2"],
                   ket=f"\\[\\begin{{aligned}} Q^* &= \\sqrt{{2DS/H}} \\\\ &= \\sqrt{{2 \\times {rb(Dy)} \\times 100 / 52}} \\\\ &= {rb(round(q_raw, 2))} \\end{{aligned}}\\] Dibulatkan ke bilangan bulat terdekat menjadi <b>{q}</b>.")]
    out["n-lot2"] = L("n-lot2", "Lot sizing 2, EOQ", "Kasus komponen B · butir 2",
        f"<p>EOQ dipinjam dari model persediaan klasik. {mark('Setiap kali persediaan tidak cukup, pesan satu lot penuh sebesar Q*')}, bukan sebesar kekurangannya.</p>",
        [
            soal_lot([2]),
            bawaan("biaya LFL", ["Teknik", "Total"], [["LFL", usd(bl['LFL']['total'])]]),
            cs(rumus(r"Q^* = \sqrt{\dfrac{2DS}{H}}", "Dipakai untuk menghitung ukuran lot EOQ",
                     [("D", r"\text{permintaan per tahun} = \bar d \times 52"), ("S", r"\text{biaya setup per pesanan}"), ("H", r"\text{biaya simpan per unit per tahun} = h \times 52"), (r"\bar d", r"\text{rata-rata kebutuhan per minggu}")]), "K"),
            tahap("lot3-q", ["Komponen", "Rumus", "Hitung"], [["Rata-rata per minggu", r"\(\bar d = \sum GR / 10\)", ""], ["Permintaan tahunan D", r"\(\bar d \times 52\)", ""],
                                                              ["Biaya setup S", "dari soal", ""], ["Biaya simpan tahunan H", r"\(h \times 52\)", ""], ["Q*", r"\(\sqrt{2DS/H}\)", ""]],
                  eoq_lk, judul="Butir 2a. Menghitung Q*", lab=2),
            kalk([("dbar", "Rata-rata kebutuhan per minggu", 5, 80, 1, 27, "", 0), ("S", "Biaya setup per pesanan ($)", 10, 300, 5, 100, "usd", 0), ("h", "Biaya simpan per unit per minggu ($)", 0.25, 5, 0.25, 1, "usd", 2)],
                 [("Q* (unit)", "Math.sqrt(2*dbar*52*S/(h*52))", "", 1), ("POQ = Q* ÷ rata-rata (minggu)", "Math.sqrt(2*dbar*52*S/(h*52))/dbar", "", 1)],
                 judul="Geser untuk melihat Q* dan interval POQ bergerak",
                 cat="Faktor 52 di D dan H saling menghapus, jadi Q* juga bisa dihitung langsung dari data mingguan, √(2 × 27 × 100 ÷ 1) = 73,48. Biaya setup naik membuat lot makin besar, biaya simpan naik membuat lot makin kecil."),
            mrp.blok_mrp(Pe, f"Butir 2b. Catatan MRP komponen B dengan EOQ = {q}", id_="lot3-eoq"),
            mrp.blok_dana(Pe, biaya, judul="Butir 2c. Biaya EOQ per minggu ($)", id_="lot3-eoq-b"),
            ringkas_biaya("EOQ"),
            jebak([f"Minggu 2 hanya kurang 30, tetapi yang diterima tetap {q}. Sisanya {q - 30} menjadi persediaan dan kena biaya simpan.",
                   "Minggu 10 menyisakan 57 unit di akhir horizon. Sisa ini tetap dihitung biaya simpannya."]),
            dibawa("Q* dan biaya EOQ", ["Hasil", "Nilai"], [["Q*", mark(str(q))], ["Rata-rata per minggu", rb(dbar)], ["Total biaya EOQ", mark(usd(bl['EOQ']['total']))]]),
        ], p="P")

    out["n-lot3"] = L("n-lot3", "Lot sizing 3, periodic order quantity (POQ)", "Kasus komponen B · butir 3",
        f"<p>POQ memakai EOQ sebagai patokan, tetapi yang dipatok jaraknya, bukan jumlahnya. {mark('Setiap pesanan menutup kebutuhan P minggu sekaligus')} sehingga tidak ada sisa yang terbawa jauh.</p>",
        [
            soal_lot([3]),
            bawaan("Q* dan biaya", ["Hasil", "Nilai"], [["Q*", str(q)], ["Rata-rata per minggu", rb(dbar)], ["Biaya LFL", usd(bl['LFL']['total'])], ["Biaya EOQ", usd(bl['EOQ']['total'])]]),
            cs(rumus(r"\begin{aligned} P &= \dfrac{Q^*}{\bar d} = \dfrac{73}{27} \\ &= 2{,}7 \approx 3 \text{ minggu} \end{aligned}", "Dipakai untuk menentukan interval POQ",
                     [("P", r"\text{jumlah minggu yang ditutup satu pesanan}"), ("Q^*", r"\text{EOQ}"), (r"\bar d", r"\text{rata-rata kebutuhan per minggu}")]), "K"),
            mrp.blok_mrp(Pp, f"Butir 3. Catatan MRP komponen B dengan POQ tiap {poq} minggu", id_="lot3-poq",
                         cat="Minggu 8 tidak ada kebutuhan, jadi pesanan ketiga digeser ke minggu 9 dan menutup minggu 9 dan 10, yaitu 30 + 55 = 85."),
            mrp.blok_dana(Pp, biaya, judul="Butir 3. Biaya POQ per minggu ($)", id_="lot3-poq-b"),
            ringkas_biaya("POQ"),
            jebak(["Jendela POQ dihitung mulai minggu pertama yang kurang, bukan dari minggu 1 terus-menerus tiap 3 minggu.",
                   "Minggu tanpa kebutuhan tidak memicu pesanan. Jendela berikutnya mulai di minggu kekurangan berikutnya."]),
            dibawa("biaya ketiga teknik", ["Teknik", "Total"], [["LFL", usd(bl['LFL']['total'])], ["EOQ", usd(bl['EOQ']['total'])], ["POQ", mark(usd(bl['POQ']['total']))]]),
        ], p="P")

    mx = max(b["total"] for b in bl.values())
    bar = "".join(f'<div class="bar-l"><span>{nm}</span><div class="bar-b"><i style="width:{100*b["setup"]/mx}%;background:var(--k1)"></i><i style="width:{100*b["hold"]/mx}%;background:var(--k2)"></i></div><b>{usd(b["total"])}</b></div>' for nm, b in bl.items())
    out["n-lot4"] = L("n-lot4", "Lot sizing 4, membandingkan LFL, EOQ, dan POQ", "Kasus komponen B · butir 4",
        f"<p>Ketiga teknik melayani kebutuhan yang sama, yang berbeda hanya cara membagi biaya setup dan biaya simpan. {mark('Teknik terbaik adalah yang total setup ditambah simpannya paling kecil')}.</p>",
        [
            soal_lot([4]),
            bawaan("biaya ketiga teknik", ["Teknik", "Setup", "Simpan", "Total"], [[nm, usd(b["setup"]), usd(b["hold"]), usd(b["total"])] for nm, b in bl.items()]),
            cs(tabel(["Teknik", "Jumlah setup", "Unit-minggu disimpan", "Biaya setup", "Biaya simpan", "Total"],
                     [[nm, b["n"], rb(b["sim"]), usd(b["setup"]), usd(b["hold"]), mark(usd(b["total"])) if nm == "POQ" else usd(b["total"])] for nm, b in bl.items()],
                     judul="Ringkasan biaya 10 minggu komponen B", sorot=[2]), "K"),
            teks(f'<div class="kartu"><div class="jdl">Komposisi biaya (hijau setup, kuning simpan)</div><div class="bar-wrap">{bar}</div></div>'),
            cs(kerangka("Kapan memakai LFL, EOQ, atau POQ", [
                "Sebutkan teknik termurah di soal beserta totalnya.",
                "Jelaskan sumbernya. LFL tanpa biaya simpan tetapi setup paling sering, EOQ setup jarang tetapi sisa persediaannya besar, POQ di tengah.",
                "Aturan umum. LFL jadi tujuan kalau setup murah (JIT). EOQ atau POQ cocok kalau biaya setup besar dan permintaan cukup rata.",
                "Catatan batas. Biaya kekurangan tidak dihitung, dan mengubah ukuran lot terlalu sering membuat sistem gelisah (nervousness)."],
                f"Teknik termurah adalah POQ dengan total {usd(bl['POQ']['total'])}, dibanding EOQ {usd(bl['EOQ']['total'])} dan LFL {usd(bl['LFL']['total'])}. LFL tidak menyimpan persediaan, tetapi melakukan {bl['LFL']['n']} kali setup sehingga biaya setupnya besar. EOQ hanya {bl['EOQ']['n']} kali setup, tetapi lot tetap {q} unit meninggalkan sisa persediaan yang besar. POQ menggabungkan kebutuhan tiga minggu dalam satu pesanan sehingga setup tinggal {bl['POQ']['n']} kali dan sisa persediaannya kecil. Karena biaya setup komponen ini tinggi dan kebutuhannya cukup rata, POQ lebih tepat. LFL baru unggul kalau biaya setup bisa ditekan rendah, seperti di sistem JIT."), "K"),
            latihan([("Berapa selisih biaya EOQ dan POQ?", bl['EOQ']['total'] - bl['POQ']['total'], 0.5, f"{usd(bl['EOQ']['total'])} − {usd(bl['POQ']['total'])} = {usd(bl['EOQ']['total']-bl['POQ']['total'])}.", "$")]),
        ], p="P")

    # ===== 10. MRP II =====
    mrows = [
        ["Komputer", "1", "", "", "", ""], ["Jam kerja (0,2 per unit)", "", "", "", "", ""], ["Jam mesin (0,2 per unit)", "", "", "", "", ""],
        ["Sisa fiberglass (1 oz per unit)", "", "", "", "", ""], ["Utang dagang ($0)", "", "", "", "", ""],
        ["Papan PC (1 per komputer)", "2", "", "", "", ""], ["Jam kerja (0,15 per unit)", "", "", "", "", ""], ["Jam mesin (0,1 per unit)", "", "", "", "", ""],
        ["Sisa tembaga (0,5 oz per unit)", "", "", "", "", ""], ["Utang bahan baku ($5 per unit)", "", "", "", "", ""],
        ["Prosesor (5 per komputer)", "4", "", "", "", ""], ["Jam kerja (0,2 per unit)", "", "", "", "", ""], ["Jam mesin (0,2 per unit)", "", "", "", "", ""],
        ["Limbah asam (0,01 oz per unit)", "", "", "", "", ""], ["Utang komponen ($10 per unit)", "", "", "", "", ""]]
    isi0 = {"0,5": "100", "5,4": "100", "10,2": "500"}
    def m2(r, c, v, ket, src):
        return dict(isi={sel(r, c): v}, src=src, ket=ket)
    mlk = [m2(1, 5, "20", "Jam kerja komputer = 0,2 jam × 100 unit = <b>20 jam</b> di minggu 8.", ["0,5"]),
           m2(2, 5, "20", "Jam mesin = 0,2 × 100 = <b>20 jam</b>.", ["0,5"]),
           m2(3, 5, "6,25 lb", "Sisa fiberglass = 1 oz × 100 = 100 oz. Satu pon (lb) = 16 ons, jadi 100 ÷ 16 = <b>6,25 lb</b>.", ["0,5"]),
           m2(4, 5, "$0", "Komputer dirakit sendiri dari papan PC dan prosesor, tidak ada pembelian di level ini, jadi utang dagang <b>$0</b>.", ["0,5"]),
           m2(6, 4, "15", "Jam kerja papan PC = 0,15 × 100 = <b>15 jam</b> di minggu 7.", ["5,4"]),
           m2(7, 4, "10", "Jam mesin = 0,1 × 100 = <b>10 jam</b>.", ["5,4"]),
           m2(8, 4, "3,125 lb", "Sisa tembaga = 0,5 oz × 100 = 50 oz = 50 ÷ 16 = <b>3,125 lb</b>.", ["5,4"]),
           m2(9, 4, "$500", "Bahan baku papan PC dibeli $5 per unit, $5 × 100 = <b>$500</b>.", ["5,4"]),
           m2(11, 2, "100", "Jam kerja prosesor = 0,2 × 500 = <b>100 jam</b> di minggu 5.", ["10,2"]),
           m2(12, 2, "100", "Jam mesin = 0,2 × 500 = <b>100 jam</b>.", ["10,2"]),
           m2(13, 2, "0,3125 lb", "Limbah asam = 0,01 oz × 500 = 5 oz = 5 ÷ 16 = <b>0,3125 lb</b>.", ["10,2"]),
           m2(14, 2, "$5.000", "Komponen prosesor dibeli $10 per unit, $10 × 500 = <b>$5.000</b>.", ["10,2"])]
    out["n-mrp2"] = L("n-mrp2", "MRP II, dari bahan ke semua sumber daya", "Contoh komputer, papan PC, dan prosesor",
        f"<p>Sesudah MRP berjalan, jadwal yang sama bisa dipakai untuk menghitung sumber daya lain. {mark('Kebutuhan sumber daya = tarif per unit × jumlah yang dibuat, di minggu barang itu dibuat')}. MRP berubah dari material requirements planning menjadi material resource planning.</p>",
        [
            kartu_soal("Komputer, papan PC, dan prosesor", [
                "Sebuah pabrik merakit <b>100 komputer di minggu 8</b> (waktu tunggu 1). Setiap komputer butuh <b>1 papan PC</b> (dibuat di minggu 7, waktu tunggu 2) dan <b>5 prosesor</b> (dibuat di minggu 5, waktu tunggu 4). Tarif sumber daya per unit diberikan di tabel.",
                "Satuan sisa produksi dalam ons (oz) dan dilaporkan dalam pon (lb), dengan 1 lb = 16 oz."],
                tabel=[("Tarif per unit", ["Barang", "Jam kerja", "Jam mesin", "Sisa produksi", "Pembelian"],
                        [["Komputer", "0,2", "0,2", "1 oz fiberglass", "$0"], ["Papan PC", "0,15", "0,1", "0,5 oz tembaga", "$5 bahan baku"], ["Prosesor", "0,2", "0,2", "0,01 oz limbah asam", "$10 komponen"]])],
                ditanya=["Susun kebutuhan jam kerja, jam mesin, sisa produksi, dan utang dagang per minggu."]),
            tahap("mrp2", ["Barang dan sumber daya", "LT", "Minggu 5", "Minggu 6", "Minggu 7", "Minggu 8"], mrows, mlk, isi0=isi0, lab=2,
                  judul="Rencana sumber daya per minggu", sorot=[0, 5, 10],
                  awal="Sel hijau muda adalah jumlah barang yang dibuat di minggu itu, dari catatan MRP. Tekan <b>Maju</b> untuk mengisi kebutuhan sumber dayanya."),
            cs(rumus(r"\text{kebutuhan sumber daya}_t = \text{tarif per unit} \times \text{jumlah dibuat}_t", "Dipakai untuk semua baris MRP II (jam kerja, jam mesin, limbah, dana)"), "K"),
            pr(kartu("Kenapa ini penting", ul(["Logikanya sama dengan rencana bruto, hanya baris yang dikalikan berganti dari unit komponen ke tarif sumber daya.",
                                              "Mendukung keberlanjutan karena emisi, sisa produksi, dan limbah cair bisa dijadwalkan juga.",
                                              "MRP II jarang berdiri sendiri. Biasanya terhubung ke pembelian, penjadwalan, kapasitas, persediaan, dan gudang."])), "O"),
            latihan([("Kalau pesanan naik menjadi 120 komputer, berapa jam kerja prosesor di minggu 5?", 120, 0.5, "Prosesor = 5 × 120 = 600 unit. Jam kerja = 0,2 × 600 = 120 jam.", "jam"),
                     ("Dengan 120 komputer, berapa utang komponen prosesor?", 6000, 0.5, "$10 × 600 = $6.000.", "$")]),
        ], p="P")

    # ===== 11. kapasitas =====
    sp = [[1, 10, 10, 12, "(2)", "", ""], [2, 14, 14, 12, "2", "", ""], [3, 13, 13, 12, "1", "", ""], [4, 10, 10, 12, "(2)", "", ""], [5, 14, 14, 12, "2", "", ""]]
    srows = [[f"Hari {r[0]}", r[1], r[2], r[3], r[4], "", ""] for r in sp]
    s0 = {}
    for i, r in enumerate(sp):
        for j, v in ((1, r[1]), (2, r[2]), (3, r[3])):
            s0[sel(i, j)] = str(v)
    slk = [dict(judul="Hitung beban", isi={sel(i, 4): sp[i][4] for i in range(5)}, src=[sel(i, 2) for i in range(5)] + [sel(i, 3) for i in range(5)],
                ket="Lebih atau kurang = jam dibutuhkan − 12 jam tersedia. Angka dalam kurung berarti kapasitas masih longgar. Hari 2 dan 5 kelebihan 2 jam, hari 3 kelebihan 1 jam."),
           dict(judul="Hari 2", isi={sel(1, 5): "Pindahkan 2 unit ke hari 1", sel(1, 6): "12"}, src=[sel(1, 4), sel(0, 4)], ket="Hari 2 kelebihan 2 jam dan hari 1 masih longgar 2 jam. Pesanan dipecah, 2 unit dikerjakan lebih awal di hari 1."),
           dict(judul="Hari 1", isi={sel(0, 5): "Terima 2 unit dari hari 2", sel(0, 6): "12"}, src=[sel(0, 4)], ket="Hari 1 menjadi 10 + 2 = 12 jam, pas dengan kapasitas."),
           dict(judul="Hari 5", isi={sel(4, 5): "Pindahkan 2 unit ke hari 4", sel(4, 6): "12"}, src=[sel(4, 4), sel(3, 4)], ket="Hari 5 kelebihan 2 jam, hari 4 longgar 2 jam. Pindahkan 2 unit ke hari 4."),
           dict(judul="Hari 4", isi={sel(3, 5): "Terima 2 unit dari hari 5", sel(3, 6): "12"}, src=[sel(3, 4)], ket="Hari 4 menjadi 12 jam."),
           dict(judul="Hari 3", isi={sel(2, 5): "Lembur, atau pindahkan 1 unit ke hari 6", sel(2, 6): "13"}, src=[sel(2, 4)],
                ket="Hari 3 kelebihan 1 jam tetapi hari di sebelahnya sudah penuh setelah dipindah. Pilihannya lembur 1 jam atau menggeser 1 unit ke hari 6. Jadwal baru tetap ditulis 13.")]
    out["n-kapasitas"] = L("n-kapasitas", "Closed-loop MRP, kapasitas, dan order splitting", "Contoh pemecahan pesanan lima hari",
        f"<p>MRP menghitung bahan tanpa melihat apakah mesin dan orangnya cukup. {mark('Closed-loop MRP mengirim umpan balik kapasitas ke rencana di atasnya')}, dan kalau beban melebihi kapasitas, rencananya direvisi.</p>",
        [
            ubin([("Rencana agregat", "lawan rencana produksi", "<p>Di level paling atas, rencana agregat dicek terhadap rencana produksi kasar.</p>"),
                  ("MPS", "lawan rough-cut", "<p>MPS dicek terhadap ketersediaan sumber daya kasar (rough-cut capacity planning).</p>"),
                  ("MRP", "lawan laporan beban", "<p>Rencana bahan dicek terhadap laporan beban (load report) tiap pusat kerja.</p>"),
                  ("Kontrol aktivitas", "lawan input/output", "<p>Di lantai produksi, aliran masuk dan keluar dipantau lewat input/output control.</p>")],
                 "Prioritas di kiri, kapasitas di kanan. Kalau tidak cocok, level di atasnya direvisi", "tangga"),
            cs(tabel(["Taktik", "Cara", "Akibat"], [["Overlapping", "Kirim sebagian lot ke operasi berikutnya sebelum seluruh lot selesai", "Waktu tunggu lebih pendek"],
                                                  ["Operations splitting", "Kerjakan operasi yang sama di dua mesin", "Setup tambahan, throughput lebih cepat"],
                                                  ["Order (lot) splitting", "Pecah pesanan, sebagian dikerjakan lebih awal atau lebih lambat", "Beban harian lebih rata"]],
                     judul="Tiga taktik meratakan beban", kiri=[1, 2]), "K"),
            kartu_soal("Pemecahan pesanan lima hari", ["Setiap unit butuh <b>1 jam kerja standar</b>, dan kapasitas tersedia <b>12 jam per hari</b>. Jumlah unit yang dipesan per hari ada di tabel."],
                       tabel=[("Pesanan", ["Hari", "1", "2", "3", "4", "5"], [["Unit dipesan", 10, 14, 13, 10, 14]])],
                       ditanya=["Ratakan beban supaya tidak ada hari yang melebihi kapasitas."]),
            tahap("split", ["Hari", "Unit dipesan", "Jam dibutuhkan", "Tersedia", "Lebih (kurang)", "Tindakan perencana", "Jadwal baru"], srows, slk, isi0=s0,
                  judul="Pemecahan pesanan"),
            pr(kartu("Kalau beban terus melebihi kapasitas", "<p class='j'>Pemecahan pesanan hanya memindah beban. Kalau beban selalu di atas kapasitas, tambah orang, tambah mesin, pakai lembur, atau subkontrak.</p>"), "O"),
        ], p="P")

    # ===== 12. DRP, jasa, ERP =====
    out["n-erp"] = L("n-erp", "MRP di jasa, DRP, dan ERP", "Perluasan MRP ke seluruh perusahaan",
        f"<p>Logika MRP tidak berhenti di pabrik. {mark('Selama ada daftar bahan dan jadwal, logika ledakan bisa dipakai di mana saja')}, dari dapur restoran sampai seluruh sistem informasi perusahaan.</p>",
        [
            ubin([("Restoran", "menu sebagai produk akhir", "<p>Hidangan adalah produk akhir, bahan dan lauk pendamping adalah komponen dependen. Contohnya BOM Buffalo Chicken Mac and Cheese.</p>"),
                  ("Rumah sakit", "operasi sebagai produk akhir", "<p>Setiap operasi butuh peralatan, bahan, dan perlengkapan yang sudah diketahui, contohnya Park Plaza Hospital di Houston.</p>"),
                  ("Hotel", "renovasi kamar", "<p>Marriott meledakkan BOM dan bill of labor untuk merenovasi setiap kamar.</p>")], "MRP di sektor jasa", "grid"),
            cs(ubin([("1. Kebutuhan bruto", "level ritel", "<p>Perkiraan permintaan di level ritel menjadi kebutuhan bruto.</p>"),
                     ("2. Kebutuhan neto", "alokasi persediaan", "<p>Persediaan yang ada dialokasikan, sisanya menjadi kebutuhan neto.</p>"),
                     ("3. Pesanan", "mundur sebesar LT", "<p>Dimundurkan sebesar waktu tunggu menjadi pengiriman pesanan terencana.</p>"),
                     ("4. Naik satu level", "gudang di atasnya", "<p>Pengiriman pesanan itu menjadi kebutuhan bruto di level rantai berikutnya, misalnya gudang regional lalu gudang pusat.</p>")],
                    "DRP (distribution resource planning), logika MRP untuk jaringan distribusi", "rantai",
                    bawah="Tujuannya pengisian ulang kecil dan sering yang menarik barang melewati jaringan."), "O"),
            cs(ubin([("Otomasi dan integrasi", "proses bisnis", "<p>ERP mengotomasi dan mengintegrasikan proses bisnis perusahaan.</p>"),
                     ("Satu basis data", "praktik bersama", "<p>Seluruh perusahaan memakai satu basis data dan praktik yang sama, data dimasukkan sekali saja.</p>"),
                     ("Informasi real time", "untuk keputusan", "<p>Informasi tersedia saat itu juga untuk semua bagian.</p>")],
                    "ERP (enterprise resource planning), tiga hal yang dilakukannya", "grid",
                    bawah="Modul di sekeliling MRP sebagai inti meliputi CRM (penjualan, pesanan, tagihan), SCM (pemasok, pembelian, pengiriman), keuangan (piutang, utang, buku besar, gaji), serta SDM dan keberlanjutan."), "O"),
            pr(tabel(["Kelebihan ERP", "Kekurangan ERP"], [["Data terintegrasi dan konsisten, dimasukkan sekali", "Sangat mahal, dari $300.000 sampai ratusan juta dolar"],
                                                       ["Biaya transaksi turun, informasi cepat dan akurat", "Kustomisasi bisa sampai 5 kali harga software"],
                                                       ["Pesanan terlihat di seluruh rantai pasok", "Perusahaan sering harus mengubah prosesnya agar cocok"],
                                                       ["Mendukung JIT dan integrasi rantai pasok", "Pembaruan merusak kustomisasi, instalasi lama"]], judul="Kelebihan dan kekurangan ERP", kiri=[0, 1]), "O"),
            cs(kerangka("Hubungan MRP, MRP II, closed-loop, DRP, dan ERP", [
                "MRP menghitung bahan dari MPS, BOM, persediaan, dan waktu tunggu.",
                "MRP II menambahkan sumber daya lain (jam kerja, jam mesin, dana, limbah) dengan logika yang sama.",
                "Closed-loop MRP menambahkan umpan balik kapasitas, rencana direvisi kalau beban melebihi kapasitas.",
                "DRP memakai logika yang sama untuk jaringan distribusi, ERP memperluasnya ke seluruh fungsi perusahaan.",
                "Tutup dengan satu kelebihan dan satu kekurangan ERP yang relevan dengan kasus."],
                "MRP menghitung kebutuhan bahan dari jadwal induk produksi, struktur produk, persediaan, dan waktu tunggu. MRP II memakai logika yang sama untuk sumber daya lain seperti jam kerja, jam mesin, dan dana sehingga perusahaan tahu kapan setiap sumber daya dibutuhkan. Closed-loop MRP menambahkan umpan balik kapasitas, yaitu kalau beban suatu pusat kerja melebihi kapasitas, jadwal di atasnya direvisi. DRP membawa logika ini ke jaringan distribusi, sedangkan ERP mengintegrasikan seluruh fungsi perusahaan dalam satu basis data. Kelebihan utamanya data yang dimasukkan sekali dan terlihat oleh semua bagian, tetapi biayanya mahal dan perusahaan sering harus mengubah prosesnya."), "K"),
        ], p="P")

    # ===== 13-16. latihan Alpha dan Hip =====
    Pa = D.alpha()
    Ra = mrp.hitung(Pa)
    la = {"AL": 0, "B": 1, "C": 2, "D": 2, "E": 3, "F": 3}
    j10 = {"B": 10, "C": 30, "D": 20, "E": 30, "F": 30}
    rows_a = [["B", "1 × Alpha", "", ""], ["C", "1 × Alpha + 2 × B", "", ""], ["D", "2 × B", "", ""], ["E", "1 × C", "", ""], ["F", "1 × C", "", ""]]
    ha = {"B": ("(1)(10)", []), "C": ("(1)(10) + (2)(10)", ["0,3"]), "D": ("(2)(10)", ["0,3"]), "E": ("(1)(30)", ["1,3"]), "F": ("(1)(30)", ["1,3"])}
    lka = [dict(judul=k, isi={sel(i, 2): ha[k][0], sel(i, 3): f"<b>{j10[k]}</b>"}, src=ha[k][1], ket=f"{k} = {ha[k][0]} = <b>{j10[k]}</b>." + (" C dipakai langsung oleh Alpha dan oleh B, jadi dijumlah." if k == "C" else ""))
           for i, k in enumerate("BCDEF")]
    out["n-sp1"] = L("n-sp1", "Latihan Alpha 1, kode level dan jumlah komponen", "Latihan produk Alpha · butir 1",
        f"<p>Alpha menguji satu hal yang sering terlewat. {mark('C muncul di level 1 dan level 2, jadi kodenya level 2')}, dan E serta F ikut turun ke level 3.</p>",
        [
            soal_alpha([1]),
            pohon(dict(items=Pa["items"], jpi=Pa["jpi"]), judul="Struktur produk Alpha", llc=la),
            tabel(["Barang", "Alpha", "B", "C", "D", "E", "F"], [["Kode level terendah"] + [la[k] for k in ["AL", "B", "C", "D", "E", "F"]]], judul="Kode level terendah"),
            tahap("alpha-j", ["Barang", "Aturan", "Hitung", "Jumlah untuk 10 Alpha"], rows_a, lka, judul="Jumlah komponen untuk 10 Alpha"),
            latihan([("Berapa C yang dibutuhkan untuk 10 Alpha?", 30, 0.5, "10 langsung dari Alpha dan 2 × 10 dari B, total 30.", "unit")]),
        ], p="P")

    out["n-sp2"] = L("n-sp2", "Latihan Alpha 2, rencana kebutuhan neto 13 minggu", "Latihan produk Alpha · butir 2",
        f"<p>Tiga MPS sekaligus dan C yang punya dua induk. {mark('Kebutuhan bruto C dijumlah dari pengiriman pesanan Alpha dan dua kali pengiriman pesanan B')}.</p>",
        [
            soal_alpha([2]),
            mrp.blok_mrp(Pa, "Catatan MRP produk Alpha (LFL)", id_="alpha-neto"),
            tabel(["Barang"] + [str(t) for t in range(1, 14)],
                  [[k] + [rb(Ra["H"][k]["POL"].get(t, 0)) if Ra["H"][k]["POL"].get(t) else "" for t in range(1, 14)] for k in Ra["urut"]],
                  judul="Jadwal pengiriman pesanan Alpha"),
            jebak(["C harus menunggu B selesai dihitung karena kodenya level 2.", "Persediaan D 100 cukup untuk kebutuhan minggu 5, jadi D baru dipesan untuk kebutuhan minggu 8."]),
            latihan([("Berapa C yang dipesan di minggu 7?", Ra["H"]["C"]["POL"].get(7, 0), 0.5, f"Kebutuhan bruto C di minggu 10 = {rb(Ra['H']['C']['GR'][10])} (Alpha 50 dan 2 × B 100), dimundurkan 3 minggu.", "unit")]),
        ], p="P")

    lfl_h = biaya_lot(D.hip(("lfl",)), "H", 50, 2)
    dbh = sum(D.HIP_GR.values()) / 10
    qh_raw = math.sqrt(2 * dbh * 52 * 50 / (2 * 52)); qh = round(qh_raw)
    eoq_h = biaya_lot(D.hip(("eoq", qh)), "H", 50, 2)
    ph = round(qh / dbh)
    poq_h = biaya_lot(D.hip(("poq", ph)), "H", 50, 2)
    bh = {"H": dict(pesan=50, simpan=2)}
    out["n-sp3"] = L("n-sp3", "Latihan sendi pinggul 1, lot for lot", "Latihan Hip Replacements · butir 1",
        f"<p>Latihan ini mengulang lot sizing dengan angka baru. {mark('LFL di sini memesan empat kali dan tidak pernah menyimpan')}.</p>",
        [
            soal_hip([1]),
            mrp.blok_mrp(D.hip(("lfl",)), "Catatan MRP sendi pinggul, LFL", id_="hip-lfl"),
            mrp.blok_dana(D.hip(("lfl",)), bh, judul="Biaya LFL per minggu ($)", id_="hip-lfl-b"),
            tabel(["Teknik", "Setup", "Simpan", "Total"], [["LFL", f"{lfl_h['n']} × $50 = {usd(lfl_h['setup'])}", usd(lfl_h['hold']), mark(usd(lfl_h['total']))]]),
            dibawa("biaya LFL", ["Teknik", "Total"], [["LFL", mark(usd(lfl_h['total']))]]),
        ], p="P")

    out["n-sp4"] = L("n-sp4", "Latihan sendi pinggul 2, EOQ dan POQ", "Latihan Hip Replacements · butir 2 sampai 4",
        f"<p>Rata-rata kebutuhan 200 ÷ 10 = 20 unit per minggu. {mark(f'Q* = √(2 × 20 × 50 ÷ 2) = {rb(round(qh_raw, 1))} ≈ {qh}, dan interval POQ = {qh} ÷ 20 ≈ {ph} minggu')}.</p>",
        [
            soal_hip([2, 3, 4]),
            bawaan("biaya LFL", ["Teknik", "Total"], [["LFL", usd(lfl_h['total'])]]),
            rumus(rf"\begin{{aligned}} \bar d &= 200/10 = 20 \\ Q^* &= \sqrt{{2 \times 20 \times 50 / 2}} = \sqrt{{1000}} = {rb(round(qh_raw, 2))} \approx {qh} \\ P &= {qh}/20 = {rb(round(qh/dbh, 2))} \approx {ph} \text{{ minggu}} \end{{aligned}}", "Q* dan interval POQ dari data mingguan"),
            mrp.blok_mrp(D.hip(("eoq", qh)), f"Butir 2. Catatan MRP EOQ = {qh}", id_="hip-eoq",
                         cat=f"Minggu 3 kurang 50, lebih besar dari satu lot {qh}, jadi diterima dua lot = {2*qh}."),
            mrp.blok_dana(D.hip(("eoq", qh)), bh, judul="Butir 2. Biaya EOQ per minggu ($)", id_="hip-eoq-b"),
            mrp.blok_mrp(D.hip(("poq", ph)), f"Butir 3. Catatan MRP POQ tiap {ph} minggu", id_="hip-poq"),
            mrp.blok_dana(D.hip(("poq", ph)), bh, judul="Butir 3. Biaya POQ per minggu ($)", id_="hip-poq-b"),
            tabel(["Teknik", "Setup", "Simpan", "Total"], [[nm, usd(b['setup']), usd(b['hold']), mark(usd(b['total'])) if nm == "POQ" else usd(b['total'])] for nm, b in (("LFL", lfl_h), ("EOQ", eoq_h), ("POQ", poq_h))],
                  judul="Butir 4. Perbandingan biaya", sorot=[2]),
            catat(f"<p class='j'>POQ paling murah ({usd(poq_h['total'])}), diikuti LFL ({usd(lfl_h['total'])}) dan EOQ ({usd(eoq_h['total'])}). EOQ mahal karena lot {qh} unit selalu menyisakan persediaan yang kena biaya simpan $2 per minggu.</p>"),
            latihan([("Berapa total biaya EOQ?", eoq_h['total'], 0.5, f"{eoq_h['n']} setup × $50 + {rb(eoq_h['sim'])} unit-minggu × $2 = {usd(eoq_h['total'])}.", "$"),
                     ("Berapa total biaya POQ?", poq_h['total'], 0.5, f"{poq_h['n']} × $50 + {rb(poq_h['sim'])} × $2 = {usd(poq_h['total'])}.", "$")]),
        ], p="P")
    return out
