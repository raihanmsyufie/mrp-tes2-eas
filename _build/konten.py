import json, importlib, sys
sys.path.insert(0, "/home/claude/web/_build")
from k_umum import *
from k_umum import kartu_soal
import k_mrp

MODUL = ["k_mrp", "k_adaan", "k_log", "k_kin", "k_kamus", "k_bonus", "k_kilat"]


def peta():
    return dict(judul="Mulai di sini", nomor="", langkah=[L("peta", "Tes 2 dan EAS MRP, dari struktur produk sampai rapor rantai pasok",
        "CPMK5 sampai CPMK8 · dikerjakan di kertas, catatan rumus dan kalkulator",
        f"<p>Materi CPMK5 sampai CPMK8 bercerita tentang satu perusahaan yang barangnya mengalir dari pemasok sampai pelanggan. {mark('MRP menghitung bahan yang dibutuhkan, pengadaan memilih pemasoknya, logistik menyimpan dan mengirim barangnya, dan pengukuran kinerja menilai hasilnya')}. Empat materi itu selalu muncul sebagai empat nomor di Tes 2 dan EAS.</p>",
        [
            alur([("1. MRP (CPMK5)", "Apa, berapa, dan kapan bahan dipesan.", "Nilai 40 sampai 50, hitungan tabel"),
                  ("2. Pengadaan (CPMK6)", "Cara membeli dan memilih pemasok.", "Nilai 25, AHP atau skor berbobot plus uraian"),
                  ("3. Logistik (CPMK7)", "Menyimpan dan mendistribusikan barang.", "Nilai 25, uraian studi kasus"),
                  ("4. Kinerja (CPMK8)", "Mengukur apakah rantai pasoknya bagus.", "Nilai 25, hitungan KPI plus interpretasi")]),
            tabel(["Ujian", "No 1", "No 2", "No 3", "No 4"], [
                ["Tes II 2025", "MRP coffee table, biaya penjepit", "Pemilihan supplier, kriteria Dickson", "Strategi distribusi FastFresh", "SCOR dan benchmarking 85% lawan 98%"],
                ["EAS 2025", "MRP produk Z, dana komponen U", "Skor berbobot MetalloTech", "Logistik internal dan eksternal FreshSnack", "ITO, OFR, lead time ElectroMart"],
                ["EAS 2024", "MRP COMPO dan DECK, dana per minggu", "Prosedur pengadaan dan e-procurement", "Penyimpanan dan distribusi susu", "Akar masalah dan Lean"],
                ["EAS 2021", "MRP produk Z, dana U V W", "–", "–", "Tujuan, SCOR, benchmark OEM"],
            ], judul="Pola soal yang pernah keluar", kiri=[1, 2, 3, 4]),
            kartu("Cara pakai halaman ini", ul([
                "Babak 1 sampai 4 membahas materi CPMK5 sampai CPMK8 lewat kasus dan latihan. Tiap babak dibuka cerita dengan kalimat penting ditebalkan dan ditutup rangkuman.",
                "Setiap soal ditulis utuh di kartu <b>Soal</b>, lengkap dengan tabel datanya. Butir yang sedang dikerjakan distabilo.",
                "Hasil yang dipakai di langkah berikutnya ditampilkan lagi di kartu <b>Bawaan</b>, jadi tidak perlu pindah halaman untuk mencari angka.",
                "Tabel MRP bisa diisi sel demi sel lewat tombol <b>Maju</b> dan <b>Mundur</b>, atau panah kiri kanan setelah tabelnya diklik. Mulai dari <b>Lembar kosong</b> kalau ingin mencoba di kertas dulu.",
                "Kotak hijau berisi kalimat yang bisa langsung ditulis di lembar jawaban. Kotak merah berisi jebakan.",
                "<a href='#kamus'>Kamus rumus</a> berisi semua rumus yang dikelompokkan beserta gunanya, bahan untuk menyusun catatan rumus sendiri.",
                "Soal yang pernah keluar di tahun sebelumnya dibahas penuh di babak <b>Bonus</b>, terpisah supaya alur utama tetap runtut.",
                "Tombol Tandai selesai menyimpan progres di browser ini."])),
            kartu("Konvensi yang dipakai", ul([
                "Persediaan di tangan di tabel MRP dicatat sebagai persediaan akhir minggu.",
                "Ukuran lot berupa angka dibaca sebagai kelipatan lot, dibulatkan ke atas.",
                "Dana MRP dibayar di minggu pesanan dilepas, kecuali soal menyebut lain."]), "catat"),
        ])])


def kumpul():
    babak = [peta()]
    for m in MODUL:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError:
            continue
        b = mod.babak()
        babak.extend(b if isinstance(b, list) else [b])
    return dict(kode="mrp-tes2-eas", merek="Tes 2 dan EAS MRP", babak=babak)


if __name__ == "__main__":
    K = kumpul()
    s = "window.KONTEN = " + json.dumps(K, ensure_ascii=False) + ";\n"
    open("/home/claude/web/situs/konten.js", "w").write(s)
    n = sum(len(b["langkah"]) for b in K["babak"])
    print(len(s) // 1024, "KB,", n, "langkah")
