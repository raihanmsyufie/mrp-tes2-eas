import json
from mrp import rb

H = json.load(open("/home/claude/web/_build/hasil.json"))


def mark(s):
    return f'<span class="mark">{s}</span>'


def teks(html):
    return dict(t="teks", html=html)


def cerita(*paras):
    return teks('<div class="cerita j">' + "".join(f"<p>{p}</p>" for p in paras) + "</div>")


def kartu(judul, html, kelas=""):
    return dict(t="kartu", judul=judul, html=html, kelas=kelas)


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def ol(items):
    return '<ol class="kertas">' + "".join(f"<li><span>{x}</span></li>" for x in items) + "</ol>"


def catat(html, judul="Yang ditulis di lembar jawaban"):
    return kartu(judul, html, "catat")


def jebak(items, judul="Jebakan"):
    return kartu(judul, ul(items), "jebak")


def rangkum(items, judul="Rangkuman"):
    return kartu(judul, ul(items), "rangkum")


def tabel(head, rows, judul=None, kiri=None, sorot=None):
    d = dict(t="tabel", head=head, rows=[[str(c) for c in r] for r in rows])
    if judul:
        d["judul"] = judul
    if kiri:
        d["kiri"] = kiri
    if sorot:
        d["sorot"] = sorot
    return d


def rumus(tex, judul=None, ket=None):
    d = dict(t="rumus", tex=tex)
    if judul:
        d["judul"] = judul
    if ket:
        d["ket"] = ket
    return d


def latihan(soal, judul="Coba dulu"):
    return dict(t="latihan", judul=judul, soal=[dict(q=q, k=k, tol=tol, jw=jw, unit=u) for q, k, tol, jw, u in soal])


def alur(items):
    return dict(t="alur", item=[dict(b=b, isi=i, small=s) for b, i, s in items])


def uji(judul, baris):
    return dict(t="uji", judul=judul, baris=baris)


def L(id_, judul, meta, kenapa, blok):
    return dict(id=id_, judul=judul, meta=meta, kenapa=kenapa, blok=blok)


def pct(x, d=1):
    return rb(round(x * 100, d)) + "%"


def rp(x):
    return "Rp" + rb(x)


def usd(x):
    return "$" + rb(x)


def pohon(P, akar=None, judul="", cat="", llc=None):
    item = {}
    for k, it in P["items"].items():
        d = dict(nama=it["nama"], anak=[[a, rb(q) if q >= 1 else frac(q)] for a, q in it.get("anak", [])])
        if llc and k in llc:
            d["llc"] = llc[k]
        item[k] = d
    return dict(t="pohon", item=item, akar=akar or list(P["jpi"].keys()), judul=judul, cat=cat)


def frac(q):
    from fractions import Fraction
    f = Fraction(q).limit_denominator(64)
    return f"{f.numerator}/{f.denominator}"


def tabel_html(head, rows, kiri=(), sorot=()):
    h = '<div class="gulir"><table class="t"><thead><tr>' + "".join(f"<th>{x}</th>" for x in head) + "</tr></thead><tbody>"
    for i, r in enumerate(rows):
        h += f'<tr class="{"sorot" if i in sorot else ""}">' + "".join(f'<td class="{"kiri" if j in kiri else ""}">{c}</td>' for j, c in enumerate(r)) + "</tr>"
    return h + "</tbody></table></div>"


def kartu_soal(judul, isi, tabel=(), ditanya=(), tahun=None, catatan=None):
    """Kartu soal utuh. isi: paragraf (list atau str). tabel: list (judul, head, rows). ditanya: list butir."""
    paras = isi if isinstance(isi, (list, tuple)) else [isi]
    h = (f'<div class="soal-tahun">{tahun}</div>' if tahun else "") + "".join(f"<p class='j'>{p}</p>" for p in paras)
    for tj, hd, rows in tabel:
        if tj:
            h += f'<div class="lbl">{tj}</div>'
        h += tabel_html(hd, rows)
    if ditanya:
        h += '<div class="dit"><b class="lbl-d">Ditanya</b><ol>' + "".join(f"<li>{d}</li>" for d in ditanya) + "</ol></div>"
    if catatan:
        h += f"<p class='j'>{catatan}</p>"
    return kartu(f"Soal · {judul}", h, "soal")


def bawaan(judul, head, rows, teks=None, kiri=(), sorot=()):
    h = (f"<p class='j'>{teks}</p>" if teks else "") + tabel_html(head, rows, kiri, sorot)
    return kartu(f"Bawaan dari langkah sebelumnya · {judul}", h, "bawa-k")


def dibawa(judul, head, rows, teks=None, kiri=(), sorot=()):
    h = (f"<p class='j'>{teks}</p>" if teks else "") + tabel_html(head, rows, kiri, sorot)
    return kartu(f"Dibawa ke langkah berikutnya · {judul}", h, "bawa-k")
