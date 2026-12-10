from k_umum import *
from k_umum import kartu_soal

AK = H["ahp_kriteria"]
NAMA = ["Inovasi", "Waktu kirim", "Kualitas", "Komunikasi", "Finansial"]


def babak():
    L_ = []
    L_.append(L("p-strategis", "Pengadaan, dari administrasi ke strategi", "CPMK6 · pengadaan dan pemilihan pemasok",
        f"<p>Barang yang dihitung MRP harus dibeli dari seseorang. {mark('Bagian pengadaan bertugas menyediakan barang dan jasa yang murah, berkualitas, dan tepat waktu')}, dan perannya ternyata jauh lebih luas dari urusan membeli.</p>",
        [
            cerita("Perusahaan manufaktur membeli tiga kelompok barang, yaitu <b>bahan baku dan komponen</b> untuk produksi, <b>capital equipment</b> seperti mesin, dan <b>MRO</b> (maintenance, repair, and operating supplies) seperti suku cadang dan alat tulis. Pengadaan juga membeli jasa, misalnya transportasi, pergudangan, dan konsultasi. Di perusahaan ritel, tugas utamanya membeli barang untuk dijual kembali.",
                   "Dulu pengadaan dianggap pekerjaan administratif. Amer (1974) mencatat pimpinan menilai pengadaan berperan pasif, dan manajernya tidak ikut keputusan strategis. Sejak 1980-an pandangan itu berubah. <b>Persaingan memaksa efisiensi dan penciptaan nilai juga terjadi di bagian pengadaan</b>, dan Carter dkk. (2007) menunjukkan pemasok ikut menciptakan inovasi produk.",
                   "Alasannya terlihat dari angka. <b>Ongkos material bisa mencapai 40 sampai 70% ongkos produk akhir</b>, jadi penghematan kecil di pembelian langsung menaikkan keuntungan."),
            tabel(["Aspek", "Kontribusi pengadaan"], [
                ["Ongkos", "Material 40 sampai 70% ongkos produk, efisiensi pengadaan menaikkan profit"],
                ["Kualitas", "Kualitas produk ditentukan kualitas bahan, pengadaan membina pemasok lewat program kualitas"],
                ["Waktu", "Memilih pemasok dengan waktu kirim pendek tanpa menaikkan harga atau menurunkan kualitas, persediaan ikut turun"],
                ["Pengembangan produk", "Pemasok kunci dilibatkan sejak awal desain sehingga time-to-market lebih cepat"],
            ], judul="Empat kontribusi pengadaan", kiri=[1]),
            cerita("Perubahan peran ini sampai mengubah namanya. Istilah <b>purchasing management</b> diganti <b>supply management</b>. National Association of Purchasing Management di Amerika menjadi Institute for Supply Management (ISM) pada 2001, dan IFPMM di Eropa menjadi IFPSM pada 2004."),
            rangkum(["Pengadaan membeli bahan baku dan komponen, capital equipment, MRO, serta jasa.",
                     "Pandangan berubah dari <b>kegiatan administratif</b> menjadi <b>kegiatan strategis</b>.",
                     "Kontribusinya pada ongkos, kualitas, waktu, dan pengembangan produk baru.",
                     "Purchasing management berganti nama menjadi supply management."]),
        ]))

    L_.append(L("p-tugas", "Enam tugas bagian pengadaan", "Tugas bagian pengadaan",
        f"<p>Kalau soal bertanya prosedur atau peran pengadaan, jawabannya hampir selalu bertumpu pada {mark('enam tugas ini')}. Pembelian rutin hanya salah satunya.</p>",
        [
            tabel(["No", "Tugas", "Isi utamanya"], [
                [1, "Merancang hubungan dengan pemasok", "Kemitraan jangka panjang atau transaksional, tergantung kritis tidaknya barang dan besar nilai pembelian. Menetapkan jumlah pemasok utama dan cadangan"],
                [2, "Memilih pemasok", "Evaluasi awal, presentasi, kunjungan lapangan. Harus sejalan dengan strategi supply chain"],
                [3, "Memilih dan menerapkan teknologi", "Dari telepon dan faksimile ke e-procurement, katalog elektronik, e-auction, e-bidding"],
                [4, "Memelihara data barang dan pemasok", "Nama, barang yang dipasok, harga, lead time, kinerja masa lalu, sertifikasi ISO 9000 atau 14000"],
                [5, "Melakukan pembelian", "Pembelian rutin atau lewat tender dan lelang, banyak negosiasi dan administrasi"],
                [6, "Mengevaluasi kinerja pemasok", "Dasar volume pembelian dan peringkat pemasok, kriterianya mencerminkan strategi"],
            ], judul="Tugas bagian pengadaan", kiri=[1, 2]),
            catat("<p class='j'><b>Tujuan pengadaan adalah mendapatkan barang atau jasa yang murah, berkualitas, dan terkirim tepat waktu</b>, dan tugasnya tidak terbatas pada pembelian rutin, tetapi juga merancang hubungan, memilih pemasok, memilih teknologi, memelihara data, dan mengevaluasi kinerja pemasok.</p>", "Kalimat siap tulis"),
            jebak(["Pemilihan pemasok harus sejalan dengan strategi. Perusahaan yang bersaing lewat inovasi mencari kemampuan desain, perusahaan yang bersaing lewat harga mencari harga murah."]),
        ]))

    L_.append(L("p-rutin", "Proses membeli rutin", "Pembelian rutin",
        f"<p>Ada dua model pembelian. {mark('Pembelian rutin dipakai untuk barang berulang yang pemasoknya sudah tetap')}, sedangkan tender dan lelang dipakai untuk barang yang pemasoknya masih harus dipilih.</p>",
        [
            tabel(["Aspek", "Pembelian rutin", "Tender atau lelang"], [
                ["Sifat kebutuhan", "Berulang", "Tidak berulang"], ["Spesifikasi", "Relatif standar", "Tidak standar, cukup kompleks"],
                ["Pemasok", "Sudah jelas dan tetap", "Masih harus dipilih"], ["Data barang", "Lengkap (kode, spesifikasi, lead time, harga)", "Belum tersedia"],
            ], judul="Dua model pembelian", kiri=[1, 2]),
            alur([("1. Permintaan", "Bagian yang butuh mengirim Purchase Requisition (PR) atau Material Requisition (MR).", "Bahan baku dari produksi, bisa dicetak otomatis dari MRP"),
                  ("2. Purchase Order", "Pengadaan mengevaluasi PR lalu mengirim PO ke pemasok.", "Tembusan ke gudang, akuntansi, dan pemakai"),
                  ("3. Monitoring", "Pengiriman dipantau secara proaktif.", "Dipercepat (expedite) atau dimundurkan kalau kebutuhan berubah"),
                  ("4. Penerimaan", "Gudang mengecek jenis, jumlah, dan kualitas.", "Incoming inspection oleh bagian kualitas"),
                  ("5. Pembayaran", "Akuntansi membayar sesuai term.", "Misalnya 30 hari setelah barang dikirim")]),
            cerita("Purchase Order memuat deskripsi barang, jumlah, satuan, harga satuan, harga total, serta <b>terms and conditions yang berlaku sebagai klausul kontrak</b>. Untuk pemasok yang terbukti kompeten, inspeksi formal saat penerimaan boleh tidak dilakukan."),
            catat(ol(["Bagian yang membutuhkan mengirim PR atau MR ke pengadaan.", "Pengadaan mengirim PO ke pemasok yang tepat, tembusan ke gudang, akuntansi, dan pemakai.",
                      "Pengadaan memantau pengiriman dan mempercepat bila perlu.", "Gudang menerima barang dan bagian kualitas memeriksanya.", "Akuntansi membayar sesuai term pembayaran."]),
                  "Kerangka jawaban prosedur pembelian rutin"),
        ]))

    L_.append(L("p-tender", "Tender, lelang, RFQ, dan RFP", "Tender dan lelang",
        f"<p>Tender dan lelang dipakai kalau aturan mewajibkannya (misalnya perusahaan milik pemerintah) atau kalau barangnya tidak standar. {mark('Pembelian memakai lelang terbalik')}, yaitu pemasok berlomba menurunkan harga.</p>",
        [
            tabel(["Aspek", "Tender", "Lelang"], [["Revisi harga", "Tidak bisa direvisi", "Boleh diturunkan sampai batas waktu"], ["Kerahasiaan", "Harga rahasia", "Harga peserta lain terlihat"], ["Sifat harga", "Statis", "Dinamis"]], judul="Tender lawan lelang", kiri=[1, 2]),
            tabel(["Lelang tradisional (menjual)", "Lelang terbalik (membeli)"], [["Penjual menghadirkan calon pembeli", "Pembeli mengundang calon pemasok"], ["Peserta menaikkan harga", "Pemasok menurunkan harga"], ["Pemenang penawar tertinggi", "Pemenang penawar terendah"]], judul="Lelang terbalik (reverse auction)", kiri=[0, 1]),
            tabel(["Dokumen", "Dipakai kalau", "Yang diminta"], [["RFQ (Request For Quotation)", "Spesifikasi sudah jelas", "Penawaran harga"], ["RFP (Request For Proposal)", "Spesifikasi belum jelas", "Proposal, spesifikasi usulan ikut dinilai"]], judul="RFQ dan RFP", kiri=[1, 2]),
            kartu("Sembilan langkah tender", ol([
                "Pemakai mendefinisikan kebutuhan.", "Pemakai mengirim PR ke pengadaan, sebaiknya didahului konsultasi. Spesifikasi, due date, dan jadwal sudah jelas.",
                "Pengadaan mengirim RFQ atau RFP ke calon pemasok, lewat undangan terbatas atau pengumuman terbuka.", "Pengadaan dan pemakai membuat kriteria penilaian.",
                "Bila perlu calon pemasok diundang untuk penjelasan kebutuhan.", "Seleksi satu tahap (semua aspek) atau dua tahap (teknis dulu, lalu harga).",
                "Pemenang ditetapkan dan kontrak dibuat.", "Pengadaan mengirim PO.", "Pengiriman dipantau dan pembayaran dilakukan, untuk proyek bisa bertahap."])),
            jebak(["Lelang di pembelian adalah lelang <b>terbalik</b>. Pemenangnya penawar terendah.",
                   "RFQ untuk spesifikasi yang <b>sudah jelas</b>, RFP untuk yang <b>belum jelas</b>. Mudah tertukar."]),
        ]))

    L_.append(L("p-kriteria", "Kriteria pemilihan pemasok", "Kriteria Dickson",
        f"<p>Memilih pemasok adalah keputusan strategis, apalagi untuk barang kritis. {mark('Kriterianya harus mencerminkan strategi supply chain dan karakter barang yang dibeli')}, jadi tidak ada daftar kriteria yang cocok untuk semua perusahaan.</p>",
        [
            cerita("Kriteria dasar yang hampir selalu dipakai adalah kualitas, harga, dan ketepatan pengiriman. Perusahaan yang bersaing lewat kecepatan menaruh <b>delivery</b> paling penting, perusahaan yang bersaing lewat harga menaruh <b>ongkos</b> paling penting.",
                   "Dickson (1966) menyurvei 170 manajer pembelian di Amerika Serikat untuk menilai 22 kriteria dengan skala 0 sampai 4. Hasilnya <b>kualitas (3,5) paling penting, delivery (3,4) kedua, sedangkan harga (2,8) hanya urutan kelima</b>."),
            tabel(["Kriteria", "Skor", "Kriteria", "Skor"], [
                ["Kualitas", "3,5", "Management and organization", "2,3"], ["Delivery", "3,4", "Operating controls", "2,2"], ["Performance history", "3,0", "Repair service", "2,2"],
                ["Warranties and claim policies", "2,8", "Attitudes", "2,1"], ["Price", "2,8", "Impression", "2,1"], ["Technical capability", "2,8", "Packaging ability", "2,0"],
                ["Financial position", "2,5", "Labor relations records", "2,0"], ["Procedural compliance", "2,5", "Geographical location", "1,9"],
                ["Communication system", "2,5", "Amount of past business", "1,6"], ["Reputation and position", "2,4", "Training aids", "1,5"], ["Desire for business", "2,4", "Reciprocal arrangements", "0,6"],
            ], judul="22 kriteria Dickson (1966), skala 0 sampai 4", kiri=[0, 2], sorot=[0, 1]),
            cerita("Kodak memberi contoh perusahaan inovatif. Kriterianya antara lain banyaknya technical support, ide inovatif, komunikasi efektif, fleksibilitas, cycle time, kemiripan tujuan, dan tingkat kepercayaan. <b>Kriteria itu mendukung strategi inovasi Kodak</b>, bukan strategi harga murah."),
            catat(ul(["Sebut tiga kriteria teratas Dickson (kualitas, delivery, performance history) lalu sambungkan ke kebutuhan kasus.",
                      "Untuk pemasok cadangan karena gangguan pasokan, risiko jangka panjang lebih penting dari harga sesaat. Kualitas dan reputasi yang rendah berisiko merusak merek.",
                      "Tutup dengan keputusan yang tegas, misalnya pemasok utama dan pemasok cadangan."]), "Cara menjawab soal pemilihan pemasok berbasis Dickson"),
        ]))

    sub = H["ahp_sub"]
    krit_w = {"Inovasi": .163, "Waktu kirim": .291, "Kualitas": .422, "Komunikasi": .045, "Finansial": .079}
    lokal = {s_[1]: s_[2] / krit_w[s_[0]] for s_ in sub}
    lokal.update({"Jarak": .603, "Kapasitas": .255, "Histori": .143})

    def soal_whs(fokus):
        dit = ["Tentukan bobot kelima kriteria dengan AHP (normalisasi matriks perbandingan berpasangan).",
               "Tentukan bobot global setiap subkriteria.",
               "Hitung nilai berbobot ketiga calon pemasok.",
               "Tentukan pemasok yang terpilih dan urutannya."]
        dit = [mark(d) if i + 1 in fokus else d for i, d in enumerate(dit)]
        return kartu_soal("Perusahaan WHS memilih pemasok lampu depan", [
            "Perusahaan WHS merakit sepeda motor dan sedang memperluas pabrik. WHS mengevaluasi <b>tiga calon pemasok lampu depan</b>. Model motor berganti tiap 2 sampai 3 tahun sehingga desain lampu ikut berubah. Rapat bagian produksi, pembelian, teknik, pemasaran, dan keuangan menghasilkan <b>lima kriteria</b> beserta subkriterianya.",
            "Hasil konsensus manajer untuk perbandingan berpasangan antarkriteria (skala 1 sampai 9) diberikan di tabel kedua. Bobot lokal subkriteria dan nilai tiap pemasok di tiap subkriteria sudah dihitung dari matriks perbandingan berpasangan masing-masing, hasilnya diberikan di tabel ketiga."],
            tabel=[("Kriteria dan subkriteria", ["Kriteria", "Subkriteria", "Yang dinilai"], [
                        ["Inovasi", "Teknologi, tim R&D", "Kemampuan merancang lampu baru"], ["Waktu kirim", "Jarak, kapasitas, histori", "Jarak, kapasitas produksi, histori ketepatan kirim"],
                        ["Kualitas", "Sertifikasi, praktik kualitas, kesan pelanggan", "ISO 9000, praktik manajemen kualitas, kesan pelanggan lain"],
                        ["Komunikasi", "Infrastruktur, manajer", "Infrastruktur IS/IT dan kemampuan manajer"], ["Finansial", "Penawaran, potensi", "Harga penawaran dan potensi penghematan"]]),
                   ("Perbandingan berpasangan kriteria (baris dibanding kolom)", ["", "Inovasi", "Waktu kirim", "Kualitas", "Komunikasi", "Finansial"], [
                        ["Inovasi", 1, "1/3", "1/3", 5, 3], ["Waktu kirim", "", 1, "1/3", 7, 5], ["Kualitas", "", "", 1, 5, 5], ["Komunikasi", "", "", "", 1, "1/3"], ["Finansial", "", "", "", "", 1]]),
                   ("Bobot lokal subkriteria dan nilai pemasok", ["Kriteria", "Subkriteria", "Bobot lokal", "Pemasok 1", "Pemasok 2", "Pemasok 3"],
                        [[s_[0], s_[1], rb(round(lokal[s_[1]], 3)), rb(s_[3][0]), rb(s_[3][1]), rb(s_[3][2])] for s_ in sub])],
            ditanya=dit, catatan="Butir yang distabilo adalah butir yang dikerjakan di langkah ini.")

    L_.append(L("p-ahp1", "AHP langkah 1 sampai 3, bobot kriteria", "Kasus perusahaan WHS · butir 1",
        f"<p>Perusahaan WHS harus memilih satu dari tiga pemasok lampu depan dengan lima kriteria yang tidak sama penting. {mark('AHP mengubah penilaian berpasangan para manajer menjadi bobot angka')}.</p>",
        [
            soal_whs([1]),
            tabel(["Langkah", "Isi"], [[1, "Tentukan kriteria pemilihan"], [2, "Tentukan bobot tiap kriteria"], [3, "Identifikasi alternatif pemasok"],
                                       [4, "Evaluasi tiap alternatif pada tiap kriteria"], [5, "Hitung nilai berbobot tiap pemasok"], [6, "Urutkan pemasok berdasarkan nilai berbobot"]], judul="Enam langkah AHP", kiri=[1]),
            tabel(["Deskripsi", "A/B", "B/A"], [["A sama penting dengan B", 1, 1], ["A sedikit lebih penting", 3, "1/3"], ["A signifikan lebih penting", 5, "1/5"], ["A jauh lebih penting", 7, "1/7"], ["A absolut lebih penting", 9, "1/9"]], judul="Skala perbandingan berpasangan"),
            cerita("Manajer hanya mengisi sel <b>di atas diagonal</b>. Diagonal selalu 1, dan sel di bawah diagonal adalah kebalikan sel di atasnya. Waktu kirim dinilai sedikit lebih penting dari inovasi, jadi di soal inovasi dibanding waktu kirim ditulis 1/3, dan waktu kirim dibanding inovasi bernilai 3.",
                   "Bobotnya didapat dalam dua gerakan. <b>Tiap sel dibagi jumlah kolomnya</b> (normalisasi), lalu <b>bobot adalah rata-rata tiap baris</b>. Coba ubah angka di matriks di bawah dan lihat bobotnya bergerak."),
            dict(t="ahp", id="ahp-whs", nama=NAMA, singkat=["C1", "C2", "C3", "C4", "C5"], A=AK["A"],
                 cat="Nilai awal adalah matriks soal. Bobotnya 0,163; 0,291; 0,422; 0,045; 0,079. Kualitas paling penting, lalu waktu kirim."),
            rumus(r"\begin{aligned} \text{jumlah kolom inovasi} &= 1 + 3 + 3 + \tfrac15 + \tfrac13 = 7{,}53 \\ n_{11} &= 1 / 7{,}53 = 0{,}133 \\ w_{\text{inovasi}} &= (0{,}133 + 0{,}071 + 0{,}161 + 0{,}238 + 0{,}209)/5 = 0{,}163 \end{aligned}", "Contoh hitung bobot inovasi"),
            kartu("Rasio konsistensi (tambahan)", "<p class='j'>AHP bisa memeriksa apakah penilaian berpasangan saling konsisten lewat CR = CI/RI, dengan CI = (λ maks − n)/(n − 1). Penilaian dianggap konsisten kalau CR ≤ 0,1. Matriks WHS punya CR 0,085, jadi konsisten. Cukup dihitung kalau soal meminta.</p>"),
            jebak(["Normalisasi membagi dengan <b>jumlah kolom</b>, bukan jumlah baris.", "Pecahan ditulis sebagai desimal saat menjumlah. 1/3 = 0,333 dan 1/7 = 0,143."]),
            latihan([("Berapa jumlah kolom waktu kirim? Isi 2 desimal.", 4.68, 0.011, "1/3 + 1 + 3 + 1/7 + 1/5 = 4,68.", ""),
                     ("Berapa bobot kualitas?", 0.422, 0.002, "Rata-rata baris kualitas yang sudah dinormalisasi = 0,422.", "")]),
            dibawa("bobot kriteria", ["Kriteria", "Bobot", "Urutan"], [["Inovasi", mark("0,163"), 3], ["Waktu kirim", mark("0,291"), 2], ["Kualitas", mark("0,422"), 1], ["Komunikasi", mark("0,045"), 5], ["Finansial", mark("0,079"), 4]]),
        ]))

    glob_rows = [[s_[0], s_[1], rb(round(lokal[s_[1]], 3)), rb(krit_w[s_[0]]), f"{rb(round(lokal[s_[1]],3))} × {rb(krit_w[s_[0]])}", mark(rb(s_[2]))] for s_ in sub]
    L_.append(L("p-ahp2", "AHP langkah 4, bobot global subkriteria", "Kasus perusahaan WHS · butir 2",
        f"<p>Tiap kriteria punya subkriteria dengan bobot lokalnya sendiri. {mark('Bobot lokal subkriteria dikali bobot kriteria induknya menjadi bobot global')}, dan seluruh bobot global berjumlah 1.</p>",
        [
            soal_whs([2]),
            bawaan("bobot kriteria", ["Kriteria", "Bobot"], [["Inovasi", mark("0,163")], ["Waktu kirim", mark("0,291")], ["Kualitas", mark("0,422")], ["Komunikasi", mark("0,045")], ["Finansial", mark("0,079")]]),
            rumus(r"w_{\text{global}} = w_{\text{lokal subkriteria}} \times w_{\text{kriteria induk}}", "Bobot global"),
            rumus(r"\begin{aligned} w_{\text{jarak}} &= 0{,}603 \times 0{,}291 = 0{,}175 \\ w_{\text{sertifikasi}} &= 0{,}628 \times 0{,}422 = 0{,}265 \end{aligned}", "Contoh hitung"),
            tabel(["Kriteria", "Subkriteria", "Bobot lokal", "Bobot kriteria", "Perkalian", "Bobot global"], glob_rows, judul="Jawaban butir 2", kiri=[0, 1]),
            cerita("Bobot global terbesar adalah <b>sertifikasi (0,265)</b> lalu <b>jarak (0,175)</b>. Artinya penilaian pemasok paling banyak ditentukan dua subkriteria itu. Jumlah seluruh bobot global = 1."),
            jebak(["Bobot lokal dalam satu kriteria berjumlah 1, sedangkan bobot global semua subkriteria berjumlah 1. Jangan tertukar saat mengalikan."]),
            dibawa("bobot global", ["Subkriteria", "Bobot global"], [[s_[1], mark(rb(s_[2]))] for s_ in sub]),
        ]))

    agg = H["ahp_agg"]
    rows = [[s_[1], mark(rb(s_[2])), rb(s_[3][0]), rb(s_[3][1]), rb(s_[3][2]), rb(round(s_[2] * s_[3][0], 3)), rb(round(s_[2] * s_[3][1], 3)), rb(round(s_[2] * s_[3][2], 3))] for s_ in sub]
    rows.append(["<b>Jumlah</b>", "1", "", "", "", f"<b>{rb(round(agg[0],3))}</b>", f"<b>{rb(round(agg[1],3))}</b>", f"<b>{rb(round(agg[2],3))}</b>"])
    mt = H["metallo"]
    L_.append(L("p-ahp3", "AHP langkah 5 dan 6, memilih pemenang", "Kasus perusahaan WHS · butir 3 dan 4",
        f"<p>Nilai tiap pemasok di tiap subkriteria didapat dengan cara yang sama seperti bobot, yaitu matriks berpasangan lalu normalisasi. {mark('Nilai akhir pemasok adalah jumlah bobot global dikali nilai pemasok di subkriteria itu')}.</p>",
        [
            soal_whs([3, 4]),
            tabel(["", "Pemasok 1", "Pemasok 2", "Pemasok 3", "Nilai"], [["Pemasok 1", 1, 5, 7, "0,723"], ["Pemasok 2", "1/5", 1, 3, "0,193"], ["Pemasok 3", "1/7", "1/3", 1, "0,083"]], judul="Asal nilai pemasok, contoh subkriteria teknologi"),
            cerita("Kasus ini butuh 12 matriks seperti di atas, satu per subkriteria. Hasilnya sudah ada di tabel soal, jadi tinggal dikalikan dengan bobot global (kartu bawaan di bawah, distabilo) lalu dijumlahkan per pemasok."),
            tabel(["Subkriteria", "Bobot global", "Nilai P1", "Nilai P2", "Nilai P3", "Bobot × P1", "Bobot × P2", "Bobot × P3"], rows, judul="Jawaban butir 3, bobot global dibawa dari langkah sebelumnya", kiri=[0], sorot=[len(rows) - 1]),
            rumus(r"\begin{aligned} S_1 &= 0{,}082 \times 0{,}723 + 0{,}082 \times 0{,}143 + 0{,}175 \times 0{,}275 + \dots + 0{,}040 \times 0{,}320 = 0{,}418 \\ S_2 &= 0{,}327, \qquad S_3 = 0{,}248 \end{aligned}", "Nilai agregat"),
            catat("<p class='j'><b>Pemasok 1 terpilih sebagai pemenang (0,418), Pemasok 2 peringkat kedua (0,327) dan bisa jadi cadangan, Pemasok 3 terakhir (0,248).</b> Pemasok 3 unggul di komunikasi dan finansial, tetapi dua kriteria itu berbobot kecil (0,045 dan 0,079) sehingga tidak cukup mengangkat nilainya.</p>", "Kalimat jawaban butir 4"),
            kartu("Versi cepat, skor berbobot langsung", "<p class='j'>Kalau soal sudah memberi bobot kriteria dan skor tiap pemasok (tanpa matriks berpasangan), cukup hitung jumlah bobot × skor. Contoh, bobot kualitas 0,4, ketepatan kirim 0,3, harga 0,2, komunikasi 0,1, dan pemasok B punya skor 8, 9, 9, 7.</p>"
                  + tabel_html(["Pemasok", "Kualitas (0,4)", "Kirim (0,3)", "Harga (0,2)", "Komunikasi (0,1)", "Skor total"], [["A", 9, 8, 7, 9, rb(round(mt["A"], 2))], ["B", 8, 9, 9, 7, f"<b>{rb(round(mt['B'], 2))}</b>"], ["C", 7, 7, 8, 8, rb(round(mt["C"], 2))]], sorot=[1])
                  + f"<p class='j'>Skor B = 0,4 × 8 + 0,3 × 9 + 0,2 × 9 + 0,1 × 7 = <b>{rb(round(mt['B'],2))}</b>, tertinggi, jadi B dipilih.</p>"),
            latihan([("Hitung kontribusi sertifikasi pada nilai Pemasok 1 (0,265 × 0,639). Isi 3 desimal.", 0.169, 0.002, "0,265 × 0,639 = 0,169.", ""),
                     ("Skor berbobot pemasok A di tabel versi cepat?", mt["A"], 0.01, f"0,4×9 + 0,3×8 + 0,2×7 + 0,1×9 = {rb(round(mt['A'],2))}.", "")]),
        ]))

    L_.append(L("p-kinerja", "Kinerja pemasok, hubungan, dan e-procurement", "Kinerja pemasok, hubungan, dan e-procurement",
        f"<p>Memilih pemasok baru separuh pekerjaan. Setelah kontrak berjalan, {mark('kinerja pemasok dipantau terus')}, hubungan dengan tiap pemasok disesuaikan nilainya, dan teknologi dipakai untuk mempercepat semuanya.</p>",
        [
            tabel(["Aspek", "Evaluasi calon pemasok", "Penilaian kinerja pemasok"], [["Fokus", "Prospek atau potensi", "Kinerja yang sudah ditunjukkan"], ["Contoh kriteria", "Kesehatan keuangan, teknologi, reputasi", "Kualitas, ketepatan waktu, fleksibilitas, harga"], ["Alasan", "Mendukung pemasok andal di masa depan", "Mencerminkan hasil pasokan yang sebenarnya"]], judul="Dua jenis penilaian", kiri=[1, 2]),
            cerita("Hasil penilaian kinerja dipakai sebagai bahan perbaikan pemasok, pertimbangan mencari pemasok alternatif, dan <b>dasar alokasi pesanan</b>. Pemasok berkinerja lebih baik mendapat pesanan lebih banyak sehingga terpacu. Umpan balik formal bisa bulanan, tiga bulanan, enam bulanan, atau tahunan.",
                   "Model hubungan juga tidak bisa disamakan untuk ribuan pemasok. Dua faktor penentunya adalah <b>tingkat kepentingan strategis barang</b> (kontribusi ke kompetensi inti, nilai pembelian per tahun, merek pemasok, risiko barang tidak tersedia) dan <b>tingkat kesulitan mengelola pembelian</b> (kompleksitas barang, kemampuan pemasok, ketidakpastian ketersediaan, kualitas, harga, dan waktu kirim)."),
            tabel(["Jenis", "Fungsi"], [["e-catalogue", "Katalog elektronik pemasok dan produknya, ada fasilitas pencarian"], ["e-auction", "Lelang elektronik, pemasok menurunkan harga, penawar terendah menang"],
                                        ["B2B market exchange", "Banyak pembeli dan penjual bertemu virtual, dikelola pihak ketiga"], ["B2B private exchange", "Transaksi rutin dengan pemasok, PO, status kirim, pembayaran, berbagi rencana produksi"]], judul="Jenis e-procurement", kiri=[1]),
            tabel(["Manfaat", "Kritik terhadap e-auction"], [["Administrasi lebih cepat, akurat, murah", "Hubungan cenderung jangka pendek, bertentangan dengan semangat kemitraan"], ["Harga lelang jauh lebih murah", "Pemenang bisa kurang kompeten, harga terlalu rendah berujung terlambat atau kualitas rendah"], ["Calon pemasok lebih banyak", "Solusinya seleksi awal, hanya pemasok bereputasi baik yang ikut"], ["Transaksi mudah dilacak, bisa dari mana saja", ""]], judul="Manfaat dan kritik", kiri=[0, 1]),
            catat(ol(["Petakan kebutuhan dan buat katalog barang serta data pemasok (e-catalogue).", "Seleksi awal pemasok supaya hanya yang bereputasi baik yang masuk sistem.",
                      "Jalankan e-auction atau e-tender untuk barang yang pemasoknya belum tetap.", "Pakai private exchange untuk PO, status kirim, dan pembayaran dengan pemasok tetap.",
                      "Pantau dan nilai kinerja pemasok dari data transaksi."]), "Kerangka jawaban langkah implementasi e-procurement"),
            rangkum(["Pembelian rutin untuk barang berulang dan standar, tender atau lelang untuk barang tidak standar atau karena aturan.",
                     "Kriteria pemilihan mencerminkan strategi supply chain. <b>AHP membobot kriteria dan memeringkat pemasok.</b>",
                     "Bobot AHP = rata-rata baris matriks yang sudah dinormalisasi. Nilai pemasok = Σ bobot global × nilai pemasok.",
                     "Kinerja pemasok dinilai terus dan menjadi dasar alokasi pesanan.",
                     "E-auction harus didahului seleksi awal supaya pemenangnya tetap kompeten."], "Rangkuman babak pengadaan"),
        ]))
    return dict(judul="CPMK6 · Pengadaan dan pemilihan pemasok", nomor="2", langkah=L_)
