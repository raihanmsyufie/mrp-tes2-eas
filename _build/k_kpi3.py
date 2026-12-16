"""Babak KPI rantai pasok versi materi baru."""
from k_umum import *


def langkah():
    out = {}

    # ===== 1. kinerja rantai pasok =====
    out["n-kin"] = L("n-kin", "Kinerja rantai pasok, apa yang dinilai dan dari sisi mana", "Kerangka Mentzer, tujuan strategis, sasaran pengukuran",
        f"<p>Rantai pasok melibatkan banyak pihak, dari pemasoknya pemasok sampai pelanggannya pelanggan. {mark('Pertanyaan pertama sebelum mengukur adalah apa yang dihargai perusahaan')} karena jawabannya menentukan apa yang layak diukur.</p>",
        [
            ubin([("Upstream", "sisi beli", "<p>Pemasok tingkat kedua dan pemasok tingkat pertama. Ini buy side.</p>"),
                  ("Focal firm", "di dalam", "<p>Perusahaan yang sedang dibahas, sisi inside.</p>"),
                  ("Downstream", "sisi jual", "<p>Pelanggan tingkat pertama dan tingkat kedua. Ini sell side.</p>")],
                 "Upstream, focal firm, dan downstream", "rantai", bawah="Kerangka Mentzer menambahkan koordinasi antarfungsi di dalam perusahaan (pemasaran, penjualan, R&D, peramalan, produksi, pembelian, logistik, keuangan) dan koordinasi antarperusahaan, semuanya di dalam lingkungan global."),
            cs(tabel(["Kemampuan rantai pasok", "Aspirasi pelanggan"], [["Beroperasi efisien", "Murah"], ["Menciptakan kualitas", "Berkualitas"], ["Cepat", "Tepat waktu"], ["Fleksibel dan inovatif", "Bervariasi"]],
                     judul="Tujuan strategis rantai pasok"), "K"),
            pr(tabel(["Pilihan nilai"], [["Pelanggan lawan karyawan"], ["Kontrol biaya lawan pembangunan organisasi"], ["Reputasi layanan lawan keuntungan"]],
                     judul="Apa yang kita hargai? Jawabannya menentukan KPI", kiri=[0]), "O"),
            cs(ubin([("Monitoring dan pengendalian", "", "<p>Memastikan sistem metrik efektif serta mengawasi ukuran, target kualitas, dan standar kegiatan rantai pasok.</p>"),
                     ("Mengomunikasikan tujuan", "", "<p>Menyampaikan tujuan organisasi ke setiap fungsi di sepanjang rantai pasok.</p>"),
                     ("Mengetahui posisi relatif", "", "<p>Melihat posisi perusahaan terhadap pesaing dan terhadap tujuan.</p>"),
                     ("Menentukan arah perbaikan", "", "<p>Mengarahkan perbaikan berkelanjutan untuk keunggulan bersaing dan memotivasi karyawan.</p>")],
                    "Empat sasaran pengukuran kinerja", "grid"), "K"),
            cs(tabel(["", "Financial evaluation", "Operational evaluation"], [
                ["Fokus", "Cost reduction", "Tingkat layanan"],
                ["Isi", "Sasaran akhir SCM adalah pengurangan biaya yang menaikkan kinerja keuangan", "Ketersediaan layanan yang mendukung target sehingga pelanggan menerima layanan terbaik"],
                ["Alat", "Cost-revenue analysis (net profit approach, activity-based costing), Strategic Profit Model, ROI dan ROA", "Cash-to-cash conversion, inventory days of supply, dwell time, on-shelf in-stock %, SC total cost, SCRT, benchmarking"]],
                judul="Evaluasi finansial lawan operasional", kiri=[1, 2]), "K"),
            pr(ubin([("Operational excellence", "lowest total cost to serve", "<p>Melayani pelanggan dengan sukses pada biaya total terendah.</p>"),
                     ("Asset utilization", "modal tetap dan kerja", "<p>Menekan modal tetap dan modal kerja yang terikat di rantai pasok.</p>")],
                    "Shareholder value model (Bowersox, 2007), dua sumber nilai pemegang saham", "grid"), "O"),
            cs(rumus(r"ROA = \text{net profit margin} \times \text{asset turnover} = \dfrac{\text{laba bersih}}{\text{penjualan}} \times \dfrac{\text{penjualan}}{\text{total aset}}",
                     "Dipakai di Strategic Profit Model", [("ROA", r"\text{return on assets}")]), "K"),
            kalk([("npm", "Net profit margin", 0.01, 0.2, 0.005, 0.05, "pct", 1), ("ato", "Asset turnover (kali)", 0.5, 4, 0.1, 2, "", 1)],
                 [("ROA", "npm*ato", "pct", 1)], judul="Dua jalan menaikkan ROA",
                 cat="Rantai pasok bisa menaikkan ROA lewat margin (biaya turun) atau lewat perputaran aset (persediaan dan modal kerja lebih ramping)."),
            latihan([("Laba bersih Rp60 juta, penjualan Rp1.200 juta, total aset Rp800 juta. Berapa ROA (%)?", 7.5, 0.05, "NPM = 60 ÷ 1.200 = 5%, ATO = 1.200 ÷ 800 = 1,5. ROA = 5% × 1,5 = 7,5%.", "%")]),
        ], p="P")

    # ===== 2. konsep KPI =====
    out["n-kpi"] = L("n-kpi", "Konsep dan penyusunan KPI", "KPI lawan metrik, ciri KPI, pola pikir lima tingkat, CSF",
        f"<p>KPI adalah metrik, tetapi tidak semua metrik adalah KPI. {mark('KPI adalah pengukuran yang penting dan bisa ditindaklanjuti')}, metrik yang tidak memicu tindakan cukup menjadi metrik pendukung.</p>",
        [
            pr(tabel(["Mengapa KPI penting"], [["Menyelaraskan semua orang dengan tujuan perusahaan"], ["Pernyataan jelas tentang tujuan, langkah, dan kinerja yang diharapkan"], ["Setiap individu tahu kontribusi hariannya pada sukses perusahaan"]], kiri=[0]), "O"),
            cs(ubin([("Mengukur proses inti", "", "<p>Ada ukuran kinerja untuk semua proses inti.</p>"),
                     ("Menambah nilai", "", "<p>Bernilai bagi pelanggan dan bagi perusahaan.</p>"),
                     ("Mendukung tujuan", "", "<p>Selaras dengan tujuan perusahaan.</p>"),
                     ("Target per departemen", "", "<p>Memberi target kinerja untuk tiap departemen.</p>"),
                     ("Dimiliki departemen", "", "<p>Dipelihara, diperiksa, dan ditindaklanjuti departemennya sendiri.</p>"),
                     ("Seimbang", "", "<p>Ukuran kinerjanya seimbang, tidak berat sebelah.</p>")], "Enam ciri KPI yang baik", "grid"), "K"),
            pr(kartu("Dashboard", "<p class='j'>Dashboard adalah alat manajer dan eksekutif untuk memantau kinerja, dan disebut kendaraan utama penyampai metrik kinerja. Contoh susunannya mengelompokkan KPI pelanggan (on-time delivery, kepuasan pelanggan), operasional (inventory days of supply, on-shelf in-stock %), dan finansial (cash-to-cash cycle, supply chain total cost).</p>"), "O"),
            cs(ubin([("1. Strategi bisnis", "overall business strategy", "<p>Apa yang ingin dicapai bisnis ini?</p>"),
                     ("2. Tujuan dan sasaran", "goals, objectives", "<p>Apa tujuan jangka pendek dan panjang untuk mencapai strategi?</p>"),
                     ("3. Key business drivers", "pendorong bisnis utama", "<p>Langkah pelaksanaan penting apa untuk memenuhi tujuan?</p>"),
                     ("4. KPI", "indikator kinerja utama", "<p>Ukuran kesuksesan apa yang terkait dengan pendorong itu?</p>"),
                     ("5. Metrik pendukung", "supporting metrics", "<p>Ukuran rinci apa yang memberi masukan dan melengkapi KPI?</p>")],
                    "Pola pikir lima tingkat, dari strategi turun ke angka", "tangga", atas="Setiap KPI harus bisa ditelusuri naik ke strategi."), "K"),
            pr(tabel(["Langkah", "Isi"], [[1, "Pahami strategi dan budaya organisasi secara jelas dan konsisten"], [2, "Tetapkan sasaran jangka pendek dan panjang"],
                                         [3, "Tentukan key business drivers"], [4, "Pilih indikator yang menunjukkan organisasi dalam keadaan baik"], [5, "Siapkan sistem untuk menghitung dan melaporkan KPI"]],
                     judul="Lima langkah proses penyusunan KPI", kiri=[1]), "O"),
            pr(kartu("Core measures of critical success factors (CSF)", "<p class='j'>Nilai pelanggan (customer value) adalah inti karena mendorong kepuasan dan retensi pelanggan. Persepsi kualitas dan citra menarik pelanggan baru. Akuisisi dan retensi bersama-sama membentuk pangsa pasar.</p>"), "O"),
            cs(kerangka("Menyusun KPI untuk satu proses (misalnya pengiriman)", [
                "Strategi. Tulis apa yang ingin dicapai, misalnya layanan cepat.",
                "Tujuan. Ubah jadi sasaran, misalnya pesanan sampai maksimal 2 hari.",
                "Driver. Sebut langkah kunci, misalnya ketepatan jadwal truk.",
                "KPI. Pilih ukuran utama, misalnya on-time delivery ≥ 97%.",
                "Metrik pendukung. Waktu muat, waktu rilis dokumen, jumlah truk siap. Tutup dengan cek SMART."],
                "Strategi perusahaan adalah unggul di kecepatan layanan. Tujuannya setiap pesanan sampai ke pelanggan paling lambat 2 hari. Pendorong utamanya adalah jadwal armada yang tepat dan dokumen pengiriman yang cepat dirilis. KPI-nya on-time delivery dengan target minimal 97% per bulan. Metrik pendukungnya waktu rilis dokumen pengiriman, waktu muat per truk, dan jumlah armada siap jalan per hari. KPI ini spesifik, terukur, dapat dicapai, realistis, dan berbatas waktu karena dihitung bulanan."), "K"),
        ], p="P")

    # ===== 3. POA =====
    out["n-poa"] = L("n-poa", "POA, kinerja aktivitas dalam tujuh dimensi", "Performance of Activity",
        f"<p>Sebelum menilai rantai pasok secara utuh, setiap aktivitasnya diukur dulu. {mark('POA mengukur kinerja satu aktivitas dari beberapa dimensi sekaligus')}.</p>",
        [
            cs(ubin([("Ongkos", "", "<p>Biaya yang terlibat dalam eksekusi aktivitas.</p>"), ("Waktu", "", "<p>Waktu yang diperlukan untuk mengerjakan aktivitas.</p>"),
                     ("Kapasitas", "", "<p>Kemampuan volume aktivitas.</p>"), ("Kapabilitas", "", "<p>Terdiri atas reliabilitas, ketersediaan, dan fleksibilitas.</p>"),
                     ("Produktivitas", "", "<p>Output relatif terhadap sumber daya.</p>"), ("Utilisasi", "", "<p>Tingkat pemakaian sumber daya.</p>"),
                     ("Outcome", "", "<p>Hasil akhir dari aktivitas.</p>"),
                     ("Reliabilitas", "bagian kapabilitas", "<p>Kehandalan aktivitas.</p>"), ("Ketersediaan", "bagian kapabilitas", "<p>Kesiapan aktivitas.</p>"),
                     ("Fleksibilitas", "bagian kapabilitas", "<p>Kemampuan menyesuaikan diri.</p>")], "Dimensi POA, klik tiap kotak", "grid"), "K"),
            cs(kerangka("Mengukur satu aktivitas dengan POA", [
                "Pilih aktivitas di kasus, misalnya pemuatan truk di gudang.",
                "Isi tiap dimensi dengan satu ukuran (ongkos per muatan, waktu muat, kapasitas per jam, dan seterusnya).",
                "Tunjukkan dimensi mana yang paling lemah dari data soal.",
                "Tutup dengan usulan perbaikan untuk dimensi itu."]), "K"),
        ], p="P")

    # ===== 4. SCOR =====
    out["n-scor"] = L("n-scor", "Model SCOR", "Supply Chain Operations Reference",
        f"<p>SCOR adalah model referensi proses dari Supply Chain Council (SCC), dipakai sebagai standar lintas industri. {mark('Lima proses inti SCOR adalah Plan, Source, Make, Deliver, dan Return')}, berulang dari pemasoknya pemasok sampai pelanggannya pelanggan.</p>",
        [
            cs(ubin([("Plan", "merencanakan", "<p>Menyeimbangkan permintaan dan pasokan, menaungi empat proses lainnya.</p>"),
                     ("Source", "mengadakan", "<p>Membeli dan menerima bahan dari pemasok.</p>"),
                     ("Make", "membuat", "<p>Mengubah bahan menjadi produk.</p>"),
                     ("Deliver", "mengirim", "<p>Mengelola pesanan, gudang, dan pengiriman ke pelanggan.</p>"),
                     ("Return", "mengembalikan", "<p>Menangani pengembalian barang, dari pelanggan maupun ke pemasok.</p>")],
                    "Lima proses SCOR", "rantai", bawah="Pendekatan blok bangunannya terdiri atas proses, metrik, best practice, dan teknologi."), "K"),
            cs(tabel(["Elemen", "Isi"], [["Business process reengineering", "Menangkap proses yang terjadi saat ini (as is) dan mendefinisikan proses yang diinginkan (to be)"],
                                         ["Benchmarking", "Mengumpulkan data kinerja perusahaan sejenis, target internal ditetapkan dari best in class"],
                                         ["Process measurement", "Mengukur, mengendalikan, dan memperbaiki proses rantai pasok"]], judul="Tiga elemen yang diintegrasikan SCOR", kiri=[1]), "K"),
            pr(tabel(["SCOR mencakup", "SCOR tidak mencakup"], [
                ["Semua interaksi pemasok dan pelanggan, dari order entry sampai invoice terbayar", "Proses administrasi penjualan"],
                ["Semua transaksi material fisik, dari pemasoknya pemasok sampai pelanggannya pelanggan", "Proses pengembangan teknologi"],
                ["Semua interaksi pasar, dari permintaan agregat sampai pemenuhan tiap pesanan", "Desain dan pengembangan produk serta proses, sebagian dukungan teknis purna-kirim"]],
                judul="Cakupan SCOR (returns ikut diperhitungkan)", kiri=[0, 1]), "O"),
            pr(tabel(["Level", "Tahap", "Isi"], [["1", "Analisis dasar persaingan", "Kebutuhan kinerja kompetitif, scorecard rantai pasok, analisis gap"],
                                                ["2", "Konfigurasi rantai pasok", "Peta geografis dan thread diagram as is dan to be"],
                                                ["3", "Menyelaraskan kinerja, praktik, dan sistem", "Peta level 2, 3, 4 as is dan to be, disconnects"],
                                                ["Implementasi", "Menerapkan proses dan sistem", "Organisasi, teknologi, proses, orang"]], judul="SCOR project roadmap", kiri=[2]), "O"),
            cs(kerangka("Memetakan aktivitas perusahaan ke SCOR", [
                "Sebut SCOR dan lima prosesnya dalam satu kalimat.",
                "Petakan aktivitas di kasus ke tiap proses (misalnya peramalan ke Plan, pembelian bahan ke Source, produksi ke Make, distribusi ke Deliver, retur ke Return).",
                "Untuk tiap proses, beri satu metrik (misalnya Deliver dengan on-time delivery).",
                "Tutup dengan benchmarking, bandingkan metrik dengan best in class untuk menentukan target."],
                "SCOR membagi rantai pasok menjadi lima proses, yaitu Plan, Source, Make, Deliver, dan Return. Di perusahaan makanan ringan, peramalan permintaan bulanan termasuk Plan, pembelian tepung dan minyak termasuk Source, penggorengan dan pengemasan termasuk Make, pengiriman ke distributor termasuk Deliver, dan penarikan produk kedaluwarsa termasuk Return. Setiap proses diberi metrik, misalnya akurasi ramalan untuk Plan dan on-time delivery untuk Deliver. Metrik ini lalu dibandingkan dengan perusahaan terbaik di industrinya sebagai target perbaikan."), "K"),
        ], p="P")

    # ===== 5. BSC =====
    out["n-bsc"] = L("n-bsc", "Balanced Scorecard dan KPI yang SMART", "Kaplan dan Norton, empat perspektif",
        f"<p>Pengukuran di banyak perusahaan cenderung berat ke angka keuangan. {mark('Balanced Scorecard menyeimbangkan ukuran keuangan dan nonkeuangan di empat perspektif')}. BSC adalah sistem manajemen, lebih luas dari sistem pengukuran.</p>",
        [
            cs(ubin([("Financial", "pemegang saham", "<p>Agar sukses secara finansial, bagaimana kita harus tampil di mata pemegang saham? Contoh ukuran EBIT, tingkat persediaan, biaya per unit, BEP, cost of poor quality, ROCE, EVA.</p>"),
                     ("Customer", "pelanggan", "<p>Untuk mencapai visi, bagaimana kita harus tampil di mata pelanggan? Contoh ukuran kepuasan pelanggan, on-time delivery, kualitas produk akhir.</p>"),
                     ("Internal business processes", "proses", "<p>Proses bisnis apa yang harus dikuasai untuk memuaskan pemegang saham dan pelanggan? Contoh ukuran DPMO, sigma level, rolled throughput yield, cycle time, rework hours.</p>"),
                     ("Learning & growth", "orang dan kemampuan", "<p>Bagaimana mempertahankan kemampuan untuk berubah dan berkembang? Contoh ukuran kualitas pelatihan, indeks kepuasan karyawan, jumlah proyek perbaikan selesai.</p>")],
                    "Empat perspektif BSC, visi dan strategi di tengah", "roda", pusat="Visi dan strategi",
                    bawah="Tiap perspektif berisi objectives, measures, targets, dan initiatives."), "K"),
            pr(tabel(["Situasi umum", "Akibatnya", "Solusi"], [["Pengukuran bias, ukuran nonkeuangan dan pelanggan kurang ditindaklanjuti", "Indikator tidak terhubung ke keuangan atau pelanggan, perbaikan tidak dilakukan atau inisiatif terlalu banyak", "Manajemen puncak fokus pada KPI yang bisa ditindaklanjuti, yaitu Balanced Scorecard (Kaplan dan Norton)"]],
                     judul="Asal-usul BSC", kiri=[0, 1, 2]), "O"),
            cs(tabel(["Ukuran keuangan dan hasil", "Ukuran nonkeuangan dan pendorong"], [["Financial", "Nonfinancial indicators"], ["External", "Internal measures"], ["Outcomes (lagging)", "Performance drivers (leading)"], ["Quantitative", "Qualitative factors"]],
                     judul="Yang diseimbangkan BSC"), "K"),
            pr(tabel(["Manfaat bagi pelanggan", "Tujuan perusahaan", "KPI individu"], [
                ["Faster service", "On time delivery", "Waktu rilis dokumen pengiriman, waktu rilis shop order, shop throughput time, waktu membuat PO, waktu membuat gambar CAD"],
                ["Higher quality", "Kualitas internal dan eksternal", "Defect rate, defect rate final inspection, scrap, kualitas pemasok"],
                ["Lower costs", "Reduce rework dan reduce waste", "Biaya rework, biaya kesalahan shop order, langkah proses non-value-added, pemakaian material"]],
                judul="Hubungan KPI dengan tujuan perusahaan", kiri=[2]), "O"),
            pr(kartu("Masalah dalam mengembangkan KPI", ul(["Pendekatan paling umum adalah brainstorming gejala masalah, membandingkan dengan indikator terkemuka, lalu memilih metrik konvensional.",
                                                           "Tim dan manajemen perlu berdiskusi apakah metrik sudah sejalan dengan strategi.",
                                                           "Jarang dipastikan apakah yang diukur memang hal yang tepat. Perhatian sering hanya pada apakah cara mengukurnya benar."])), "O"),
            cs(ubin([("S", "Specific", "<p>Jelas dan spesifik.</p>"), ("M", "Measurable", "<p>Dapat diukur.</p>"), ("A", "Achievable", "<p>Dapat dicapai.</p>"),
                     ("R", "Realistic", "<p>Realistis.</p>"), ("T", "Timely", "<p>Berbatas waktu.</p>")], "Susun setiap KPI secara SMART", "rantai",
                    bawah="Pengukuran diarahkan pada rantai pasok yang berkelanjutan (sustainable) dan tidak berhenti pada efisiensi jangka pendek."), "K"),
            cs(kerangka("Menyusun BSC untuk satu perusahaan", [
                "Tulis visi atau strategi perusahaan di kasus dalam satu kalimat.",
                "Buat satu KPI untuk tiap perspektif (financial, customer, internal process, learning and growth), lengkap dengan target angka dan periode.",
                "Tunjukkan hubungan sebab-akibat, misalnya pelatihan menaikkan kualitas proses, lalu kepuasan pelanggan, lalu laba.",
                "Cek keempat KPI dengan SMART dan tutup dengan satu inisiatif."],
                "Strategi perusahaan adalah menjadi distributor paling tepat waktu di wilayahnya. Di perspektif learning and growth, KPI-nya jumlah jam pelatihan staf gudang minimal 20 jam per orang per tahun. Pelatihan itu mendukung perspektif proses internal dengan KPI waktu siklus pesanan maksimal 24 jam. Proses yang cepat menaikkan perspektif pelanggan dengan KPI on-time delivery minimal 97% per bulan. Pelanggan yang puas mendukung perspektif finansial dengan KPI biaya distribusi per unit turun 5% dalam satu tahun. Keempat KPI ini spesifik, terukur, realistis, dan berbatas waktu."), "K"),
        ], p="P")
    return out
