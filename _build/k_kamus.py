from k_umum import *


def grup(judul, rows):
    t = tabel(["Rumus", "Dipakai untuk", "Muncul saat soal bilang", "Catatan"], rows, judul=judul, kiri=[1, 2, 3])
    t["kelas"] = "tumpuk"
    return t


def babak():
    blok = [
        kartu("Cara pakai kamus", ul([
            "Tabel dikelompokkan per materi, urut sesuai urutan nomor di ujian.",
            "Kolom <b>Dipakai untuk</b> menjelaskan gunanya, kolom <b>Muncul saat soal bilang</b> berisi kata kunci di soal yang menandai rumus itu.",
            "Nomor rumus dalam kurung sama dengan nomor di babak materi, jadi tiap rumus bisa dirunut ke contohnya.",
            "Semua rumus ditulis lengkap. Pilih sendiri mana yang perlu masuk catatan rumus ujian."])),
        grup("1. MRP, struktur dan jumlah", [
            [r"\(\text{komponen} = q_{\text{per induk}} \times \text{kebutuhan induk}\)  (5.1)", "Jumlah total komponen tanpa waktu", "\"hitung jumlah setiap komponen\", \"BOM\"", "Komponen dengan dua induk dijumlahkan"],
            ["Kode level = level paling bawah barang muncul", "Urutan menghitung barang", "\"low-level coding\", barang dipakai di dua tempat", "Barang dihitung setelah semua induknya"],
        ]),
        grup("2. MRP, rencana bruto dan neto", [
            [r"\(POL(t - LT) = \text{dibutuhkan}(t)\)  (5.2)", "Menggeser kebutuhan ke minggu pesan", "\"kapan dipesan\", \"rencana kebutuhan bruto\"", "Hasil ≤ 0 berarti terlambat"],
            [r"\(GR_{komp}(t) = \sum q \times POL_{induk}(t)\)  (5.6)", "Kebutuhan bruto komponen", "struktur bertingkat", "Ambil dari pengiriman pesanan induk"],
            [r"\(NR(t) = \max(0,\; GR + SS - OH_{t-1} - SR_t)\)  (5.3)", "Kekurangan yang harus dipesan", "\"persediaan di tangan\", \"penerimaan terjadwal\", \"pengaman\"", "SS = 0 kalau tidak disebut"],
            [r"\(POR = NR\) atau \(\lceil NR/Q \rceil \times Q\)", "Jumlah yang diterima", "\"LFL\", \"ukuran lot 100\", \"kelipatan 500\", \"satuan ribuan\"", "Kelipatan dibulatkan ke atas"],
            [r"\(OH(t) = OH_{t-1} + SR_t + POR_t - GR_t\)  (5.4)", "Persediaan akhir minggu", "semua soal MRP", "Minggu 0 = persediaan awal"],
            [r"\(POL(t - LT) = POR(t)\)  (5.5)", "Minggu pesanan dilepas", "\"jadwal pemesanan\", \"jadwal produksi sub komponen\"", ""],
        ]),
        grup("3. MRP, lot sizing dan biaya", [
            [r"\(EOQ = \sqrt{2DS/H}\), \(D = \bar d \times 52\), \(H = h \times 52\)  (5.7)", "Ukuran pesanan tetap", "\"teknik EOQ\", \"bandingkan LFL dan EOQ\"", "Data mingguan diubah ke tahunan"],
            [r"\(TC = n_{pesan} \times S + \sum OH \times h\)  (5.8)", "Membandingkan teknik lot", "\"teknik lot sizing termurah\"", "Kolom Awal tidak dijumlah"],
            [r"\(\text{Dana}(t) = p \cdot POL_t + S\,[POL_t>0] + h \cdot OH_t\)  (5.9)", "Uang disiapkan tiap minggu", "\"dana yang disediakan dan kapan\", \"uang tiap akhir minggu\"", "Bayar saat pesan kecuali soal menyebut lain"],
            [r"\(h_{minggu} = h_{bulan}/4\)", "Menyamakan satuan biaya simpan", "\"$0,2/unit/bulan\" di rencana mingguan", "Tulis asumsi 1 bulan = 4 minggu"],
        ]),
        grup("4. Pengadaan, AHP dan skor berbobot", [
            [r"\(a_{ji} = 1/a_{ij}\), \(a_{ii} = 1\)", "Melengkapi matriks berpasangan", "\"perbandingan berpasangan\", skala 1 sampai 9", "Isi hanya di atas diagonal"],
            [r"\(n_{ij} = a_{ij} / \sum_i a_{ij}\)", "Normalisasi", "\"tentukan bobot kriteria\"", "Dibagi jumlah kolom"],
            [r"\(w_i = \frac{1}{n}\sum_j n_{ij}\)", "Bobot kriteria", "\"bobot\", \"urutan kepentingan\"", "Rata-rata baris"],
            [r"\(w_{global} = w_{lokal} \times w_{kriteria}\)", "Bobot subkriteria", "subkriteria di bawah kriteria", "Jumlah semua bobot global = 1"],
            [r"\(S_k = \sum w_{global} \times \text{nilai}_k\)", "Nilai akhir pemasok", "\"pilih supplier\", \"peringkat\"", "Terbesar jadi pemenang"],
            [r"\(\text{Skor} = \sum w_j \times x_{kj}\)", "Skor berbobot langsung", "bobot dan skor sudah diberikan", "Contoh MetalloTech"],
            [r"\(CI = (\lambda_{maks} - n)/(n - 1)\), \(CR = CI/RI\)", "Cek konsistensi", "\"konsisten\", \"rasio konsistensi\"", "Di luar PPT, CR ≤ 0,1"],
        ]),
        grup("5. Kinerja rantai pasok", [
            [r"\(ITO = \text{HPP atau penjualan} / \bar I\)  (8.1)", "Perputaran persediaan", "\"inventory turnover\", \"perputaran persediaan\"", "Pakai HPP kalau ada"],
            [r"\(\bar I = (I_{awal} + I_{akhir})/2\)  (8.4)", "Rata-rata persediaan", "persediaan awal dan akhir diberikan", ""],
            [r"\(DOI = \text{hari periode} / ITO\)  (8.6)", "Hari persediaan", "\"days of inventory\"", "Satu kuartal = 90 hari"],
            [r"\(SOR = \text{hari stock-out} / \text{hari periode}\)  (8.7)", "Seberapa sering kehabisan", "\"stock-out rate\"", ""],
            [r"\(OFR = \text{tepat waktu} / \text{total pesanan}\)  (8.2)", "Pemenuhan pesanan", "\"order fulfillment rate\"", "Dalam persen"],
            [r"\(OTD = \text{dikirim tepat waktu} / \text{total}\)  (8.8)", "Ketepatan waktu kirim", "\"on-time delivery\"", "Tepat waktu tapi rusak tetap dihitung"],
            [r"\(POR = \text{pesanan sempurna} / \text{total}\)  (8.9)", "Pesanan tanpa cacat sama sekali", "\"perfect order rate\"", "Tepat waktu dan benar"],
            [r"\(DPMO = \frac{\text{cacat}}{\text{unit} \times \text{peluang}} \times 10^6\)  (8.10)", "Tingkat cacat Six Sigma", "\"DPMO\", \"Six Sigma\"", "Standar 3,4"],
            [r"\(\%\text{turun} = (\text{sebelum} - \text{sesudah})/\text{sebelum}\)  (8.3)", "Besar perbaikan", "\"persentase penurunan\"", "Dibagi nilai sebelum"],
            [r"\(LT = \sum \text{waktu aktivitas berurutan}\)", "Lead time total", "\"aktivitas dilakukan berurutan\"", ""],
            [r"\(\text{gap} = \text{target atau benchmark} - \text{aktual}\)", "Kesenjangan kinerja", "\"kesenjangan\", \"benchmark\"", "Persen ditulis poin persentase"],
            [r"\(\text{tambahan} = \text{target} \times N - \text{aktual}\)", "Pesanan tambahan supaya target tercapai", "\"berapa tambahan pesanan\"", "Dibulatkan ke atas"],
            [r"\(\text{rugi LT} = \Delta hari \times \% \times N \times \text{nilai pesanan}\)", "Dampak finansial lead time", "\"potensi kehilangan pendapatan\"", ""],
            [r"\(\text{rugi OFR} = \Delta OFR \times N \times \text{kompensasi}\)", "Dampak finansial pemenuhan", "\"biaya kompensasi\"", ""],
            [r"\(\text{rugi CPO} = \Delta CPO \times N\)", "Dampak biaya per pesanan", "\"cost per order\"", "Ketiganya dijumlah"],
            [r"\(\text{weeks of supply} = I / (\text{HPP}/52)\)", "Lama persediaan cukup", "benchmark OEM (EAS 2021)", "Di luar PPT, Heizer dan Render"],
            [r"\(\%\text{aset di persediaan} = I / \text{total aset}\)", "Beban persediaan pada aset", "benchmark OEM (EAS 2021)", "Di luar PPT"],
        ]),
        kartu("Daftar hafalan non-rumus", ul([
            "Tiga bahan MRP, yaitu JPI, struktur produk atau BOM, catatan persediaan.",
            "Enam baris catatan MRP, yaitu kebutuhan bruto, penerimaan terjadwal, persediaan di tangan, kebutuhan neto, penerimaan pesanan terencana, pengiriman pesanan terencana.",
            "Enam tugas pengadaan, yaitu merancang hubungan, memilih pemasok, memilih teknologi, memelihara data, membeli, mengevaluasi kinerja.",
            "Lima langkah pembelian rutin, yaitu PR atau MR, PO, monitoring, penerimaan, pembayaran.",
            "Kriteria Dickson teratas, yaitu kualitas 3,5, delivery 3,4, performance history 3,0, harga 2,8.",
            "Empat strategi penyimpanan, yaitu JIT, EOQ, VMI, cross-docking.",
            "Lima dimensi kinerja, yaitu reliabilitas, responsivitas, agilitas, biaya, aset.",
            "Lima proses SCOR, yaitu Plan, Source, Make, Deliver, Return.",
            "Empat perspektif BSC, yaitu keuangan, pelanggan, proses bisnis internal, pembelajaran dan pertumbuhan."]), "catat"),
    ]
    return dict(judul="Kamus rumus", nomor="", langkah=[L("kamus", "Kamus rumus Tes 2 dan EAS", "Semua rumus CPMK5 sampai CPMK8, dikelompokkan beserta gunanya",
        f"<p>Halaman ini bahan untuk menyusun catatan rumus sendiri. {mark('Tiap rumus ditulis bersama gunanya dan kata kunci soal yang memanggilnya')}, jadi saat ujian yang dicari cukup kata kuncinya.</p>", blok)])
