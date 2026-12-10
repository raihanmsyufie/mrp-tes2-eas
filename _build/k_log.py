from k_umum import *


def babak():
    L_ = []
    L_.append(L("l-konsep", "Logistik, internal dan eksternal", "CPMK7 · PPT Konsep Dasar Logistik (Mike Prastuti, 2024)",
        f"<p>Barang sudah dihitung dan pemasoknya sudah dipilih. Sekarang barang itu harus bergerak, dari pemasok ke gudang, dari gudang ke lini produksi, lalu ke pelanggan. {mark('Logistik adalah perencanaan, pelaksanaan, dan pengendalian aliran barang, jasa, dan informasi dari titik asal ke titik tujuan')}.</p>",
        [
            kartu("Sumber materi", "<p class='j'>PPT CPMK7 tahun 2026 belum ada di folder, jadi babak ini memakai PPT 2024 dari dosen yang sama. Kalau PPT baru keluar, isinya dicocokkan lagi.</p>", "catat"),
            cerita("Tujuan logistik adalah membuat bahan baku, komponen, dan produk jadi tersedia <b>dalam jumlah tepat, waktu tepat, dan biaya optimal</b>. Cakupannya manajemen persediaan, transportasi, penyimpanan, distribusi, dan pengelolaan informasi di sepanjang rantai pasok.",
                   "Soal ujian sering meminta aktivitas logistik dipilah. <b>Logistik internal terjadi di dalam perusahaan</b>, sedangkan <b>logistik eksternal melibatkan pihak luar</b>, yaitu pemasok, pengangkut, gudang pihak ketiga, dan pelanggan."),
            tabel(["Logistik internal", "Logistik eksternal"], [
                ["Manajemen bahan baku (penerimaan, penyimpanan, persiapan bahan)", "Pengadaan dan hubungan dengan pemasok"],
                ["Pengendalian produksi (aliran barang dalam proses)", "Transportasi (memilih moda darat, laut, udara)"],
                ["Distribusi internal (pemindahan antarbagian atau antargudang)", "Distribusi ke pelanggan"],
                ["Manajemen inventori (cegah overstock dan stockout)", "Manajemen rantai pasok bersama mitra"],
                ["Manajemen gudang (penempatan, pengemasan, penandaan)", "Persediaan eksternal (gudang pihak ketiga, 3PL)"],
                ["Pengelolaan limbah dan daur ulang", ""],
            ], judul="Aktivitas logistik", kiri=[0, 1]),
            tabel(["Strategi dan teknologi", "Isinya"], [["Just-in-Time (JIT)", "Mengurangi persediaan dengan mengatur waktu kedatangan bahan tepat saat dibutuhkan"], ["Lean manufacturing", "Mengurangi pemborosan dalam proses logistik"],
                                                       ["Teknologi", "WMS (gudang), TMS (transportasi), RFID, IoT"], ["Digitalisasi rantai pasok", "Mengintegrasikan dan mengotomatisasi aliran informasi dan material"]], judul="Strategi dan teknologi logistik", kiri=[1]),
            tabel(["Tantangan", "Contoh dampaknya"], [["Permintaan berfluktuasi", "Perencanaan persediaan sulit"], ["Ketergantungan pada pemasok", "Bahan terlambat, produksi berhenti"], ["Biaya transportasi tinggi", "Kenaikan bahan bakar dan tarif"], ["Keberlanjutan", "Tekanan mengurangi emisi dan limbah"]], judul="Tantangan logistik manufaktur", kiri=[1]),
            jebak(["Pemindahan barang antargudang milik sendiri termasuk <b>logistik internal</b> (distribusi internal), walaupun barangnya diangkut truk.",
                   "Keterlambatan dari pemasok dan pengiriman ke toko termasuk <b>logistik eksternal</b>."]),
        ]))

    L_.append(L("l-simpan", "Penyimpanan barang", "Subtopik penyimpanan",
        f"<p>Fungsi gudang lebih luas dari tempat menaruh barang. {mark('Penyimpanan mencakup perencanaan, pengendalian, dan pengelolaan barang supaya selalu tersedia dengan biaya optimal')}, dan sebagian besar soal penyimpanan menanyakan strategi yang cocok untuk masalah tertentu.</p>",
        [
            tabel(["Tujuan penyimpanan", "Penjelasan"], [["Memenuhi permintaan pelanggan", "Terutama saat permintaan berfluktuasi"], ["Menjaga kelancaran produksi", "Bahan baku dan komponen tersedia"], ["Mengantisipasi permintaan musiman", "Stok disiapkan sebelum musim ramai"], ["Mengurangi biaya pengiriman darurat", "Stok cukup sehingga tidak perlu kirim mendadak"]], judul="Tujuan", kiri=[1]),
            tabel(["Jenis persediaan", "Isinya"], [["Bahan baku", "Bahan dasar produksi"], ["Barang dalam proses (WIP)", "Barang setengah jadi"], ["Barang jadi", "Siap dijual atau didistribusikan"], ["Safety stock", "Stok tambahan untuk ketidakpastian permintaan atau pasokan"], ["Buffer stock", "Stok penyangga untuk keterlambatan pasokan atau lonjakan permintaan"]], judul="Jenis persediaan", kiri=[1]),
            tabel(["Strategi", "Cara kerja", "Cocok untuk masalah"], [
                ["Just-in-Time (JIT)", "Pesan hanya saat dibutuhkan produksi", "Biaya simpan tinggi, barang cepat rusak, overstock"],
                ["Economic Order Quantity (EOQ)", "Jumlah pesan optimal yang meminimalkan biaya pesan dan simpan", "Permintaan relatif stabil, biaya pesan dan simpan diketahui"],
                ["Vendor Managed Inventory (VMI)", "Pemasok mengelola stok di lokasi pelanggan", "Sering kehabisan stok, permintaan ritel naik turun"],
                ["Cross-docking", "Barang diterima lalu langsung dikirim tanpa disimpan lama", "Gudang penuh, produk umur pendek, distribusi lambat"],
            ], judul="Strategi penyimpanan, bahan utama soal esai", kiri=[1, 2]),
            tabel(["Kelompok", "Isinya"], [["Teknologi", "WMS, barcode dan RFID, AS/RS (penyimpanan dan pengambilan otomatis)"], ["Faktor yang memengaruhi", "Permintaan, lead time, biaya penyimpanan, ruang gudang, risiko dan ketidakpastian"],
                                         ["Prinsip", "FIFO (masuk dulu keluar dulu, cegah kedaluwarsa), LIFO, quality control sebelum disimpan"], ["Tantangan", "Overstock dan understock, barang rusak atau kedaluwarsa, biaya simpan tinggi, fluktuasi permintaan"]], judul="Teknologi, faktor, prinsip, tantangan", kiri=[1]),
            catat(ul(["Bahan mudah rusak (susu, makanan segar) dijawab dengan <b>gudang berpendingin, FIFO, quality control saat penerimaan</b>, dan pemantauan suhu dengan IoT.",
                      "Overstock karena permintaan fluktuatif dijawab dengan <b>VMI atau JIT</b>, ditambah peramalan yang lebih baik.",
                      "Selalu sebut alasan strategi dipilih dan dampaknya ke biaya atau ketersediaan."]), "Pola jawaban"),
        ]))

    L_.append(L("l-distribusi", "Distribusi barang", "Subtopik distribusi",
        f"<p>{mark('Distribusi memindahkan produk dari produsen ke pelanggan tepat waktu, dalam kondisi baik, dan dengan biaya efisien')}. Pilihan saluran, model, dan strateginya menentukan cepat lambatnya barang sampai.</p>",
        [
            tabel(["Kelompok", "Pilihan", "Keterangan"], [
                ["Saluran", "Langsung", "Produsen ke konsumen tanpa perantara"], ["", "Tidak langsung", "Lewat distributor, grosir, atau pengecer"],
                ["", "Multi-level", "Beberapa perantara untuk jangkauan luas"], ["", "Digital", "Lewat platform e-commerce"],
                ["Model", "Intensif", "Banyak pengecer, produk sehari-hari"], ["", "Selektif", "Pengecer tertentu, produk yang butuh saran teknis"], ["", "Eksklusif", "Satu atau dua pengecer, produk premium"],
                ["Strategi", "Direct shipment", "Langsung dari pabrik ke pelanggan tanpa gudang"], ["", "Lewat warehouse", "Melewati satu atau lebih gudang"], ["", "Cross-docking", "Mengalir lewat fasilitas cross-dock tanpa disimpan lama"],
            ], judul="Saluran, model, dan strategi distribusi", kiri=[2]),
            tabel(["Kelompok", "Isinya"], [["Aktivitas utama", "Manajemen transportasi, gudang dan penyimpanan sementara, pengemasan, pengelolaan informasi"], ["Teknologi", "TMS, GPS, IoT (memantau suhu), blockchain"],
                                         ["Faktor", "Permintaan pasar, biaya transportasi, kondisi geografis, peraturan pemerintah, infrastruktur"], ["Tantangan", "Fluktuasi permintaan, kenaikan bahan bakar, risiko kerusakan, keterbatasan infrastruktur, isu lingkungan"]], judul="Aktivitas, teknologi, faktor, tantangan", kiri=[1]),
            catat(ul(["Biaya antarpulau tinggi dijawab dengan <b>gudang regional atau pusat distribusi</b> dekat pasar dan konsolidasi muatan.",
                      "Kemacetan kota besar dijawab dengan <b>pengiriman di luar jam sibuk, rute dioptimalkan dengan TMS dan GPS</b>, atau gudang kecil di pinggir kota.",
                      "Kerusakan selama distribusi dijawab dengan <b>rantai dingin (cold chain), kemasan pelindung, dan pemantauan IoT</b>."]), "Pola jawaban"),
        ]))

    L_.append(L("l-esai", "Menjawab esai studi kasus logistik", "Kerangka yang dipakai untuk semua soal CPMK7",
        f"<p>Soal CPMK7 selalu berupa perusahaan dengan tiga atau empat masalah. {mark('Nilai penuh datang dari jawaban yang memilah masalah, memberi strategi yang cocok, lalu menjelaskan dampaknya')}.</p>",
        [
            kartu("Kerangka jawaban", ol([
                "Identifikasi tiap masalah dan beri label internal atau eksternal.",
                "Untuk tiap masalah, sebut penyebab yang paling mungkin dalam satu kalimat.",
                "Pilih strategi dari daftar materi (JIT, EOQ, VMI, cross-docking, gudang regional, cold chain, TMS, FIFO) dan sebut alasan cocoknya.",
                "Tulis dampak yang diharapkan ke biaya, waktu, atau kerusakan barang.",
                "Kalau diminta berkelanjutan, tambahkan moda rendah emisi, konsolidasi muatan, atau kemasan ramah lingkungan."])),
            tabel(["Masalah di soal", "Jenis", "Strategi yang cocok"], [
                ["Bahan baku rusak di gudang", "Internal", "Gudang berpendingin, FIFO, quality control, IoT suhu"],
                ["Pemindahan antargudang lama", "Internal", "Penjadwalan transfer, WMS, tata letak gudang"],
                ["Overstock di gudang pusat", "Internal", "JIT atau VMI, peramalan permintaan"],
                ["Keterlambatan ke toko atau kota jauh", "Eksternal", "Gudang regional, cross-docking, 3PL"],
                ["Kemacetan dan biaya transportasi tinggi", "Eksternal", "TMS, optimasi rute, konsolidasi muatan"],
                ["Barang rusak selama pengiriman", "Eksternal", "Cold chain, kemasan pelindung, pemantauan IoT"],
            ], judul="Peta masalah ke strategi", kiri=[0, 2]),
            rangkum(["Logistik internal di dalam perusahaan, eksternal melibatkan pemasok, pengangkut, dan pelanggan.",
                     "Empat strategi penyimpanan utama adalah <b>JIT, EOQ, VMI, dan cross-docking</b>.",
                     "Distribusi dibedakan menurut saluran, model, dan strategi pengiriman.",
                     "Jawaban esai dinilai dari pemilahan masalah, kecocokan strategi, dan dampak yang dijelaskan."], "Rangkuman babak logistik"),
        ]))
    return dict(judul="CPMK7 · Konsep dasar logistik", nomor="3", langkah=L_)
