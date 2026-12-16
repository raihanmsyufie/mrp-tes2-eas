"""Data soal dari tiga materi baru (MRP, pengadaan, KPI)."""
def awesome(oh=True, ohF=5):
    it = {
        "A": dict(nama="Kit Awesome", lt=1, oh=10, anak=[("B", 2), ("C", 3)]),
        "B": dict(nama="Komponen B", lt=2, oh=15, anak=[("D", 2), ("E", 2)]),
        "C": dict(nama="Komponen C", lt=1, oh=20, anak=[("E", 2), ("F", 2)]),
        "E": dict(nama="Komponen E", lt=2, oh=10),
        "F": dict(nama="Komponen F", lt=3, oh=ohF, anak=[("D", 2), ("G", 1)]),
        "D": dict(nama="Komponen D", lt=1, oh=10),
        "G": dict(nama="Komponen G", lt=2, oh=0),
    }
    if not oh:
        for v in it.values():
            v["oh"] = 0
    return dict(minggu=8, items=it, jpi={"A": {8: 50}})

LOT_GR = [35, 30, 40, 0, 10, 40, 30, 0, 30, 55]
def lot_b(lot):
    return dict(minggu=10, items={"B": dict(nama="Komponen B", lt=1, oh=35, lot=lot)},
                jpi={"B": {i + 1: v for i, v in enumerate(LOT_GR) if v}})

def alpha(lot=None):
    it = {
        "AL": dict(nama="Alpha", lt=1, oh=10, anak=[("B", 1), ("C", 1)]),
        "B": dict(nama="B", lt=2, oh=20, anak=[("D", 2), ("C", 2)]),
        "C": dict(nama="C", lt=3, oh=0, anak=[("E", 1), ("F", 1)]),
        "D": dict(nama="D", lt=1, oh=100),
        "E": dict(nama="E", lt=1, oh=10),
        "F": dict(nama="F", lt=1, oh=50),
    }
    return dict(minggu=13, items=it, jpi={"AL": {8: 50, 11: 50, 13: 100}})

HIP_GR = {3: 50, 6: 35, 7: 15, 9: 100}
def hip(lot):
    return dict(minggu=10, items={"H": dict(nama="Sendi pinggul", lt=1, oh=0, lot=lot)}, jpi={"H": dict(HIP_GR)})
