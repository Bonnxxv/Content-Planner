"""Membuat PDF dari isi.py.  Jalankan: uv run --with pypdf python bangun.py
waktu.json (hasil cek_audio.py) mengisi durasi tiap bab dan penanda waktu tiap subjudul."""
import html, json, pathlib, re, subprocess, sys
import isi as M, gambar as G
from ucap import kata

SINI = pathlib.Path(__file__).resolve().parent
PDF = SINI.parent / "Dari Kartu Berlubang sampai SSD.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W = json.loads((SINI / "waktu.json").read_text()) if (SINI / "waktu.json").exists() else {}
PLAY = '<svg class="pl" viewBox="0 0 10 10"><path d="M1.5 .5 9.5 5 1.5 9.5z"/></svg>'


def t(s):
    s = re.sub(r"\{([^|}]*)\|[^}]*\}", r"\1", s)
    s = re.sub(r"(\d) (MB|GB|TB|KB|Mb|cm|dolar|persen|menit|detik|lapis|inci)", r'<span class="nb1">\1 \2</span>', s)  # angka dan satuannya jangan terpisah baris
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)


def jam(d): return f"{int(d) // 60}:{int(d) % 60:02d}"  # dibulatkan ke bawah supaya tidak melewati awal subjudul


def badan(hal):
    o = [f'''<section class="sampul"><div class="atas">Bacaan dan audio</div><h1>{M.JUDUL}</h1><p class="sub">{M.SUBJUDUL}</p>
<svg class="hias" viewBox="0 0 400 150">{"".join(f'<rect x="{x * 20}" y="{y * 20}" width="12" height="16" rx="2" fill="{"#257de0" if x > 12 else "#191919"}" fill-opacity="{1 if (x * 7 + y * 11 + x * y) % 3 else .12}"/>' for x in range(20) for y in range(7))}</svg>
<p class="bawah">Januari 2027</p></section>''']
    total = sum(v["durasi"] for v in W.values())
    baris = "".join(f'<a class="di" href="#b{i}"><span class="n">{i}</span><span class="j">{b["judul"]}</span><span class="w">{jam(W.get(b["slug"], {"durasi": 0})["durasi"])}</span><span class="h">{hal.get(f"b{i}", "")}</span></a>' for i, b in enumerate(M.BAB, 1))
    lamp = "".join(f'<a class="di" href="#{k}"><span class="n"></span><span class="j">{n}</span><span class="w"></span><span class="h">{hal.get(k, "")}</span></a>' for k, n in (("kamus", "Kamus istilah"), ("sumber", "Sumber dan catatan angka")))
    o.append(f'''<section class="bab isi"><h2 class="polos">Isi</h2><div class="kep"><span></span><span>Bab</span><span>Audio</span><span>Hal.</span></div>{baris}{lamp}
<div class="kotak"><b>Cara membacanya sambil mendengarkan</b><br>Tiap bab punya satu file audio dengan nomor yang sama, total {round(total / 60) if W else "0"} menit. Tanda {PLAY} di samping subjudul menunjukkan menit dan detik di file audio bab itu, jadi kamu bisa berhenti lalu lanjut dari subjudul mana pun. Gambar, tabel, kamus, dan sumber tidak dibacakan. Kalau mau mendengarkan tanpa berhenti, putar 00-lengkap.m4a.</div></section>''')
    for i, b in enumerate(M.BAB, 1):
        w = W.get(b["slug"], {"durasi": 0, "sub": []})
        o.append(f'<section class="bab" id="b{i}"><div class="kepala"><span class="nb">Bab {i}</span><span class="au">{PLAY} {b["slug"]}.mp3, {jam(w["durasi"])}</span></div><h2>{b["judul"]}</h2>')
        k = 0
        for jenis, x in b["isi"]:
            if jenis == "h":
                o.append(f'<h3{' class="baru"' if x == "Kasus RX7" else ""}>{t(x)}<span class="jm">{PLAY} {jam(w["sub"][k]) if w["sub"] else "0:00"}</span></h3>'); k += 1
            elif jenis == "p": o.append(f"<p>{t(x)}</p>")
            else: o.append(getattr(G, x)())
        o.append("</section>")
    o.append('<section class="bab" id="kamus"><h2 class="polos">Kamus istilah</h2><dl>' + "".join(f"<div><dt>{a}</dt><dd>{t(b)}</dd></div>" for a, b in M.KAMUS) + "</dl></section>")
    s = "".join(f'<li><b>{a}:</b> ' + ", ".join(f'<a href="{html.escape(u)}">{html.escape(n)}</a>' for n, u in l) + "</li>" for a, l in M.SUMBER)
    o.append(f'''<section class="bab" id="sumber"><h2 class="polos">Sumber dan catatan angka</h2>
<p><b>Angka milikmu sendiri.</b> Semua kecepatan RX7, hard disk HGST, dan SSD bawaan MacBook berasal dari tes di laptop kamu pada 21 dan 22 Desember 2026, serta 2 Januari 2027. Tes HGST lewat USB 2.0, jadi kecepatan file besarnya dibatasi jalur, bukan hard disknya.</p>
<p><b>Yang masih perkiraan.</b> Jenis sel RX7, waktu pemulihan cache, dan hitungan umur SSD adalah perkiraan. Jumlah siklus tulis tiap jenis sel adalah patokan umum, bisa berbeda di tiap merek.</p>
<p><b>Yang bisa cepat berubah.</b> Jumlah lapis flash, kapasitas terbesar, dan harga adalah keadaan sampai akhir 2026.</p>
<p>Sumber lain bisa diklik:</p><ul class="sb">{s}</ul></section>''')
    return "".join(o)


CSS = '''
@page{size:170mm 240mm;margin:18mm 20mm 18mm;@bottom-center{content:counter(page);font:9pt "Avenir Next";color:#777}}
@page depan{margin:0;@bottom-center{content:none}}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact}
body{margin:0;font:11pt/1.52 Charter,Georgia,serif;color:#191919;hyphens:manual}
.nb1{white-space:nowrap}p{margin:0 0 .72em;orphans:3;widows:3}a{color:inherit;text-decoration:none}
svg text,.kepala,h1,h2,h3,figcaption,table,.di,.kep,.kotak,dt,.sampul,.jm{font-family:"Avenir Next","Helvetica Neue",sans-serif}
.pl{width:.62em;height:.62em;fill:#257de0;vertical-align:.02em}
.sampul{page:depan;width:170mm;height:240mm;padding:26mm 20mm;background:#f3f1ec;position:relative;break-after:page;overflow:hidden}
.sampul .atas{font-size:10.5pt;font-weight:600;color:#257de0}.sampul h1{font-size:33pt;line-height:1.12;margin:9mm 0 6mm;font-weight:700;max-width:125mm;text-wrap:balance}
.sampul .sub{font-size:13pt;line-height:1.45;max-width:112mm;color:#444}.hias{position:absolute;left:20mm;bottom:42mm;width:130mm}.sampul .bawah{position:absolute;left:20mm;bottom:20mm;font-size:10pt;color:#666;margin:0}
.bab{break-before:page}.isi{break-before:auto}
.kepala{display:flex;justify-content:space-between;font-size:9.5pt;font-weight:600;color:#666;border-bottom:1px solid #cfcabf;padding-bottom:2.2mm}.kepala .nb{color:#257de0}
h2{font-size:22pt;line-height:1.18;margin:7mm 0 6mm;font-weight:700;text-wrap:balance}h2.polos{margin-top:0}
h3{font-size:13pt;line-height:1.3;margin:1.5em 0 .45em;font-weight:700;break-after:avoid;display:flex;justify-content:space-between;align-items:baseline;gap:6mm}
.jm{font-size:9pt;font-weight:500;color:#666;white-space:nowrap}
h3.baru{break-before:page;margin-top:0}figure{margin:4.5mm 0 5mm;break-inside:avoid}figure svg{width:100%;display:block}figure .pl{width:.62em}
figcaption{font-size:8.8pt;line-height:1.42;color:#555;margin-top:2.5mm}
.garis .tl{display:grid;grid-template-columns:13mm 7mm 1fr;font:9.8pt/1.35 "Avenir Next";align-items:start;position:relative;padding-bottom:2.3mm}
.garis i{width:8px;height:8px;border-radius:50%;background:#257de0;margin:4px auto 0;position:relative;z-index:1}.garis .tl:not(:last-child)::after{content:"";position:absolute;left:16.5mm;top:9px;bottom:-9px;width:1px;margin-left:-.5px;background:#cfcabf}
.garis b{font-variant-numeric:tabular-nums}.garis span{color:#555}.garis strong{color:#191919;margin-right:1.5mm}
table.t{width:100%;border-collapse:collapse;font-size:9.3pt;line-height:1.4}.t th{text-align:left;font-weight:600;color:#555;border-bottom:1.5px solid #191919;padding:0 3mm 1.6mm 0;vertical-align:bottom}.t td{border-bottom:1px solid #dcd8ce;padding:2mm 3mm 2mm 0;vertical-align:top}.t td:last-child,.t th:last-child{padding-right:0}
.di,.kep{display:grid;grid-template-columns:8mm 1fr 14mm 11mm;font-size:11pt;padding:2.1mm 0;border-bottom:1px solid #dcd8ce}.kep{font-size:9pt;color:#666;padding-top:0}.di .n{color:#257de0;font-weight:700}.di .w,.di .h,.kep span:nth-child(n+3){text-align:right;font-variant-numeric:tabular-nums}.di .w{color:#666}
.kotak{background:#f3f1ec;border-radius:2mm;padding:4mm 5mm;font-size:9.8pt;line-height:1.5;margin-top:8mm}
dl{margin:0;font-size:10pt;line-height:1.45}dl div{display:grid;grid-template-columns:38mm 1fr;gap:4mm;padding:1.7mm 0;border-bottom:1px solid #dcd8ce;break-inside:avoid}dt{font-weight:600;font-size:9.6pt}dd{margin:0}
#sumber p,.sb{font-size:10pt;line-height:1.5}.sb{padding:0;list-style:none;margin:0}.sb li{padding:1.1mm 0;border-bottom:1px solid #e6e2d9;break-inside:avoid}.sb a{color:#1c62b5;text-decoration:underline;text-underline-offset:2px}
'''


def cetak(hal):
    f = SINI / "bacaan.html"
    f.write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{M.JUDUL}</title><style>{CSS}</style></head><body>{badan(hal)}</body></html>', encoding="utf8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={PDF}", f.as_uri()], check=True, capture_output=True, timeout=90)


def halaman():
    from pypdf import PdfReader
    r, h = PdfReader(PDF), {}
    teks = [re.sub(r"^\d+ ", "", re.sub(r"\s+", " ", p.extract_text())) for p in r.pages]  # nomor halaman terbaca paling dulu
    for i in range(1, len(M.BAB) + 1):
        h[f"b{i}"] = next(n for n, x in enumerate(teks, 1) if x.startswith(f"Bab {i} "))
    h["kamus"] = next(n for n, x in enumerate(teks, 1) if x.startswith("Kamus istilah"))
    h["sumber"] = next(n for n, x in enumerate(teks, 1) if x.startswith("Sumber dan catatan"))
    return h, len(teks)


if __name__ == "__main__":
    cetak({}); h, n = halaman(); cetak(h); assert halaman()[0] == h
    print(PDF.name, n, "halaman", h)
