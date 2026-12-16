from k_umum import *


def babak():
    blok = [
        tabel(["No ujian", "Urutan minimal di kertas", "Waktu kira-kira"], [
            ["1. MRP", "Pohon dengan level, tabel data, kerangka catatan MRP semua barang, isi level demi level per minggu, tabel dana, kalimat jawaban", "40 menit"],
            ["2. Pengadaan", "Kalau angka, matriks, jumlah kolom, normalisasi, bobot, nilai pemasok, pemenang. Kalau uraian, prosedur atau kriteria Dickson lalu keputusan tegas", "20 menit"],
            ["3. Logistik", "Pilah masalah internal dan eksternal, strategi per masalah dengan alasan, dampak", "20 menit"],
            ["4. Kinerja", "Tulis rumus, substitusi, hasil, bandingkan target, tafsirkan, rekomendasi untuk KPI terburuk", "20 menit"],
        ], judul="Urutan kerja tiap nomor", kiri=[1]),
        tabel(["Angka", "Dari mana", "Nilai"], [
            ["Baut Jati Mandiri total", "4 × 800 + 2 × 200", "3.600"], ["Pesanan baut Jati Mandiri", "kelipatan 500", "1.000 di mg 3, 2.000 di mg 5"],
            ["Bobot AHP IndoMotor", "rata-rata baris", "0,163; 0,291; 0,422; 0,045; 0,079"], ["Nilai pemasok IndoMotor", "Σ bobot × nilai", "0,418; 0,327; 0,248"],
            ["LFL lawan EOQ satu komponen", "TC", "$700 lawan $775"], ["ITO dan OFR Perusahaan A", "1,5 juta/0,5 juta, 1.080/1.200", "3 kali, 90%"],
            ["DPMO Global Fulfillment", "200/50.000 dan 80/50.000", "4.000 jadi 1.600"], ["Dampak Transindo", "120 + 40 + 260", "Rp420 juta"],
        ], judul="Angka kunci untuk cek cepat", kiri=[1]),
        jebak([
            "Kebutuhan komponen diambil dari <b>pengiriman pesanan induk</b>, bukan dari kebutuhan bruto induk.",
            "Barang dengan dua induk, semua kebutuhannya dikumpulkan dulu sebelum persediaan dipakai.",
            "Neto dibandingkan dengan persediaan <b>akhir minggu sebelumnya</b>.",
            "Kelipatan lot dibulatkan ke atas, sisanya jadi persediaan.",
            "Pesanan yang jatuh di minggu 0 atau negatif ditulis sebagai terlambat.",
            "Biaya pesan per pesanan lawan per unit, biaya simpan per bulan lawan per minggu.",
            "AHP dibagi jumlah <b>kolom</b>, bobot dari rata-rata <b>baris</b>.",
            "DPMO dibagi unit × peluang, bukan unit saja.",
            "Kesenjangan persen ditulis dalam poin persentase."], "Kesalahan paling sering"),
    ]
    return dict(judul="Jalur kilat", nomor="", langkah=[L("kilat", "Jalur kilat sebelum ujian", "Urutan minimal, angka kunci, dan kesalahan paling sering",
        f"<p>Halaman ini untuk dibaca terakhir sebelum masuk ruang ujian. {mark('Isinya urutan kerja tiap nomor dan jebakan yang paling sering memakan nilai')}.</p>", blok)])
