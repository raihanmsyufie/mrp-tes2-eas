"""Data soal MRP (PPT 2026, latihan 2026, dan soal ujian lama)."""

# Contoh 1-3 slide 2026, PT Motor Maju
MOTOR = dict(minggu=8, jpi={"A": {8: 50}}, items={
    "A": dict(nama="Sepeda motor", lt=1, oh=10, anak=[("B", 2), ("C", 1), ("D", 1)]),
    "B": dict(nama="Roda", lt=1, oh=20, anak=[("E", 1), ("F", 1)]),
    "C": dict(nama="Rangka", lt=2, oh=5, anak=[("G", 8)]),
    "D": dict(nama="Mesin", lt=3, oh=0, anak=[("G", 4)]),
    "E": dict(nama="Velg", lt=2, oh=10),
    "F": dict(nama="Ban", lt=1, oh=30),
    "G": dict(nama="Baut", lt=1, oh=100),
})
MOTOR_BIAYA_SLIDE = {  # Rp ribu, pesan per unit, rakit per unit, simpan per unit per minggu
    "A": dict(harga=100, simpan=5, rakit=20),
    "B": dict(harga=20, simpan=1, rakit=5),
    "C": dict(harga=30, simpan=2, pesan_unit=3),
    "D": dict(harga=50, simpan=2, pesan_unit=5),
    "E": dict(harga=10, simpan=1, pesan_unit=1),
    "F": dict(harga=8, simpan=1, pesan_unit=1),
    "G": dict(harga=1, simpan=0.5, pesan_unit=0.5),
}

# Latihan dosen 2026, CV Jati Mandiri
JATI = dict(minggu=8, jpi={"M": {6: 80, 8: 120}}, items={
    "M": dict(nama="Meja belajar", lt=1, oh=20, anak=[("T", 1), ("K", 4), ("L", 1)]),
    "T": dict(nama="Daun meja", lt=2, oh=30, sr={3: 20}),
    "K": dict(nama="Kaki meja", lt=1, oh=40, anak=[("S", 4)]),
    "L": dict(nama="Laci", lt=1, oh=0, anak=[("B", 1), ("P", 1)]),
    "B": dict(nama="Badan laci", lt=2, oh=10),
    "P": dict(nama="Pegangan laci", lt=1, oh=25, anak=[("S", 2)]),
    "S": dict(nama="Baut", lt=1, oh=200, lot=("kel", 500)),
})

# Contoh 5 slide, lot sizing
LOT_GR = [35, 30, 40, 0, 10, 40, 30, 0, 30, 55]
LOT5 = dict(oh=35, lt=1, S=100, h=1)

# ---------------- soal ujian lama ----------------
# Tes II 2025 no 1, coffee table
COFFEE = dict(minggu=11, jpi={"CT": {8: 640, 11: 400}}, items={
    "CT": dict(nama="Coffee table", lt=1, anak=[("AT", 1), ("CAT", 0.125), ("LEM", 0.0625), ("PD", 1)]),
    "AT": dict(nama="Atasan", lt=1),
    "CAT": dict(nama="Cat (galon)", lt=1, lot=("kel", 1)),
    "LEM": dict(nama="Lem (galon)", lt=1, oh=10, lot=("kel", 1)),
    "PD": dict(nama="Perakit dasar", lt=1, anak=[("KK", 4), ("JP", 2), ("JL", 2)]),
    "KK": dict(nama="Kaki", lt=1, anak=[("TP", 1)]),
    "JP": dict(nama="Penjepit pendek", lt=1),
    "JL": dict(nama="Penjepit panjang", lt=1),
    "TP": dict(nama="Tutup penjepit", lt=1, lot=("kel", 1000)),
})
COFFEE_BIAYA = {"JP": dict(rakit=1, pesan=10, simpan=0.25), "JL": dict(rakit=0.5, pesan=10, simpan=0.5)}

# EAS 2025 B1 (V terdiri dari 2 U)
Z25 = dict(minggu=15, jpi={"Z": {8: 200, 15: 300}}, items={
    "Z": dict(nama="Produk Z", lt=2, oh=30, anak=[("X", 2), ("Y", 3)]),
    "X": dict(nama="Komponen X", lt=2, anak=[("U", 1), ("V", 2)]),
    "Y": dict(nama="Komponen Y", lt=1, oh=25, anak=[("U", 1), ("W", 4)]),
    "V": dict(nama="Komponen V", lt=1, lot=("kel", 150), anak=[("U", 2)]),
    "U": dict(nama="Komponen U", lt=3, lot=("kel", 100)),
    "W": dict(nama="Komponen W", lt=2, lot=("kel", 125)),
})
# EAS 2021 A (tanpa V -> U)
Z21 = dict(minggu=15, jpi={"Z": {8: 200, 15: 300}}, items={
    "Z": dict(nama="Produk Z", lt=2, oh=30, anak=[("X", 2), ("Y", 3)]),
    "X": dict(nama="Komponen X", lt=2, anak=[("U", 1), ("V", 2)]),
    "Y": dict(nama="Komponen Y", lt=1, oh=25, anak=[("U", 1), ("W", 4)]),
    "U": dict(nama="Komponen U", lt=3, lot=("kel", 100)),
    "V": dict(nama="Komponen V", lt=1, lot=("kel", 150)),
    "W": dict(nama="Komponen W", lt=2, lot=("kel", 125)),
})
Z_BIAYA = {"U": dict(harga=4, pesan=45, simpan=0.05), "V": dict(harga=7, pesan=50, simpan=0.05), "W": dict(harga=5, pesan=65, simpan=0.05)}

# EAS 2024 no 1, COMPO dan DECK
AUDIO = dict(minggu=8, jpi={"CO": {8: 100}, "DE": {5: 150}}, items={
    "CO": dict(nama="COMPO", lt=2, oh=15, anak=[("E", 2), ("C", 3)]),
    "DE": dict(nama="DECK", lt=2, oh=5, anak=[("C", 2), ("D", 1), ("E", 1)]),
    "C": dict(nama="Komponen C", lt=1, oh=50, anak=[("D", 2), ("E", 1)]),
    "D": dict(nama="Subkomponen D", lt=1, oh=60),
    "E": dict(nama="Subkomponen E", lt=1, oh=30),
})
AUDIO_BIAYA = {"D": dict(harga=4, pesan=50, simpan=0.2), "E": dict(harga=5, pesan=65, simpan=0.2)}

# Tes II 2023/2024 no 3, meja kursi tamu
MEUBEL = dict(minggu=12, jpi={"MK": {7: 100, 12: 150}}, items={
    "MK": dict(nama="Set meja kursi", lt=1, anak=[("MJ", 1), ("KR", 4)]),
    "MJ": dict(nama="Meja", lt=2, oh=20, anak=[("AA", 1), ("KA", 4)]),
    "KR": dict(nama="Kursi", lt=1, oh=30, anak=[("AB", 1), ("KA", 4), ("SD", 1)]),
    "AA": dict(nama="Alas A", lt=1, lot=("kel", 50), anak=[("KY", 2), ("KC", 1)]),
    "AB": dict(nama="Alas B", lt=2, oh=20, ss=15, anak=[("KY", 2), ("KN", 2)]),
    "KA": dict(nama="Kaki", lt=2, lot=("kel", 100), anak=[("KY", 1)]),
    "SD": dict(nama="Sandaran", lt=1, oh=25, ss=15, anak=[("KN", 1), ("BS", 1)]),
    "KY": dict(nama="Kayu", lt=1, lot=("kel", 100)),
    "KC": dict(nama="Kaca", lt=3),
    "KN": dict(nama="Kain", lt=2),
    "BS": dict(nama="Busa", lt=1, oh=30, ss=25),
})
