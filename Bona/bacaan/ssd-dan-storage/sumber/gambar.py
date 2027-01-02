"""Gambar dan tabel (SVG dan HTML). Biru = cepat, oranye = lambat, di semua gambar."""
B, O, INK, MUT, GRID, SOFT = "#257de0", "#f47230", "#191919", "#666666", "#dddddd", "#f3f1ec"


def fig(svg, cap):
    return f'<figure>{svg}<figcaption>{cap}</figcaption></figure>'


def garis_waktu():
    d = [("1890", "Kartu berlubang", "60 juta kartu untuk sensus Amerika"),
         ("1951", "Pita magnetik", "UNISERVO, untuk komputer UNIVAC"),
         ("1956", "Hard disk", "IBM RAMAC, 3,75 MB dalam satu lemari"),
         ("1971", "Floppy disk", "8 inci, 80 KB"),
         ("1980", "Hard disk kecil", "Seagate ST-506, 5 MB, 1.500 dolar"),
         ("1987", "Flash NAND", "Fujio Masuoka, Toshiba"),
         ("1991", "SSD flash", "SunDisk, 20 MB, sekitar 1.000 dolar"),
         ("2000", "Flashdisk USB", "8 MB"),
         ("2008", "SSD untuk orang biasa", "Intel X25-M, disusul TRIM pada 2009"),
         ("2011", "NVMe", "Jalur yang dibuat khusus untuk flash"),
         ("2013", "Flash tiga dimensi", "Samsung, 24 lapis"),
         ("2026", "Sekarang", "Flash 321 lapis, hard disk 44 TB, pita 40 TB")]
    r = "".join(f'<div class="tl"><b>{a}</b><i></i><span><strong>{b}</strong> {c}</span></div>' for a, b, c in d)
    return f'<figure class="garis"><div>{r}</div><figcaption>Gambar 1. Perjalanan storage dari 1890 sampai sekarang.</figcaption></figure>'


def harddisk():
    rings = "".join(f'<circle cx="150" cy="120" r="{r}" fill="none" stroke="#c9c5bb" stroke-width="1"/>' for r in (40, 55, 70, 85))
    s = f'''<svg viewBox="0 0 520 240" role="img">
<circle cx="150" cy="120" r="100" fill="{SOFT}" stroke="#b9b4a8" stroke-width="1.5"/>{rings}
<circle cx="150" cy="120" r="16" fill="#fff" stroke="#b9b4a8" stroke-width="1.5"/>
<path d="M 79.3 73.2 A 85 85 0 0 1 104 48.6" fill="none" stroke="{B}" stroke-width="7" stroke-linecap="round"/>
<path d="M 97 184.5 A 84 84 0 0 0 150 204" fill="none" stroke="{MUT}" stroke-width="1.5" marker-end="url(#p)"/>
<defs><marker id="p" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 8 4 0 8z" fill="{MUT}"/></marker></defs>
<line x1="285" y1="205" x2="203" y2="86" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>
<circle cx="285" cy="205" r="12" fill="{INK}"/><circle cx="203" cy="86" r="6" fill="{O}" stroke="#fff" stroke-width="2"/>
<path d="M 246 108 A 105 105 0 0 0 222 96" fill="none" stroke="{MUT}" stroke-width="0"/>
<g font-size="12.5" fill="{INK}">
<text x="330" y="52" font-weight="600">1. Lengan bergeser</text><text x="330" y="69" fill="{MUT}">ke jalur yang benar</text>
<text x="330" y="106" font-weight="600">2. Piringan berputar</text><text x="330" y="123" fill="{MUT}">sampai data lewat di kepala baca</text>
<text x="330" y="160" font-weight="600">Total sekitar 10 milidetik</text><text x="330" y="177" fill="{MUT}">untuk sekali melompat</text></g>
<g font-size="11" fill="{MUT}"><circle cx="336" cy="209" r="4" fill="{O}"/><text x="346" y="213">kepala baca</text><line x1="420" y1="209" x2="436" y2="209" stroke="{B}" stroke-width="6" stroke-linecap="round"/><text x="444" y="213">data dicari</text></g></svg>'''
    return fig(s, "Gambar 2. Hard disk dilihat dari atas. Dua gerakan ini harus ditunggu setiap kali datanya pindah tempat.")


def tingkat_sel():
    out, x = "", 30
    for nama, bit, n in (("SLC", 1, 2), ("MLC", 2, 4), ("TLC", 3, 8), ("QLC", 4, 16)):
        h = 128 / n
        sel = "".join(f'<rect x="{x}" y="{20 + i * h + .75:.2f}" width="84" height="{h - 1.5:.2f}" fill="{B}" fill-opacity="{(.10 + .80 * (n - 1 - i) / (n - 1)):.2f}"/>' for i in range(n))
        out += sel + f'<text x="{x + 42}" y="170" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">{nama}</text><text x="{x + 42}" y="187" text-anchor="middle" font-size="12" fill="{INK}">{bit} bit, {n} tingkat</text>'
        x += 125
    out += f'<line x1="72" y1="208" x2="440" y2="208" stroke="{MUT}" stroke-width="1.2" marker-end="url(#q)"/><defs><marker id="q" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 8 4 0 8z" fill="{MUT}"/></marker></defs><text x="256" y="226" text-anchor="middle" font-size="12" fill="{MUT}">makin murah per GB, makin lambat ditulis, makin pendek umurnya</text>'
    return fig(f'<svg viewBox="0 0 520 234" role="img">{out}</svg>', "Gambar 3. Ember yang sama, jumlah garis yang berbeda. Di QLC, jarak antar garisnya paling sempit.")


def halaman_buku():
    def buku(x, y, nama, isi):
        o = f'<rect x="{x}" y="{y}" width="112" height="64" rx="5" fill="none" stroke="#b9b4a8" stroke-width="1.5"/><text x="{x}" y="{y - 7}" font-size="11.5" font-weight="600" fill="{INK}">{nama}</text>'
        for i, c in enumerate(isi):
            px, py = x + 7 + (i % 4) * 25.5, y + 7 + (i // 4) * 27
            f = {"v": B, "x": "#d9d5cb", "b": O, " ": "#ffffff"}[c]
            o += f'<rect x="{px}" y="{py}" width="21.5" height="23" rx="2" fill="{f}" stroke="{"#cfcabf" if c == " " else "none"}"/>'
            if c == "x":
                o += f'<path d="M{px + 5} {py + 6}l11.5 11M{px + 16.5} {py + 6}l-11.5 11" stroke="#8a8578" stroke-width="1.6"/>'
        return o
    langkah = [("1. File diubah", "Versi baru ditulis di halaman", "kosong, versi lama dicoret.", "vxvvxvxv", "bbb     "),
               ("2. Sisanya disalin", "Halaman yang masih berlaku", "dipindah ke buku B.", "vxvvxvxv", "bbbvvvvv"),
               ("3. Buku A dihapus", "Sekaligus satu buku penuh,", "lalu siap dipakai lagi.", "        ", "bbbvvvvv")]
    o = ""
    for i, (t, a, b, p, q) in enumerate(langkah):
        x = 14 + i * 174
        o += f'<text x="{x}" y="16" font-size="12.5" font-weight="700" fill="{INK}">{t}</text><text x="{x}" y="33" font-size="11.5" fill="{MUT}">{a}</text><text x="{x}" y="48" font-size="11.5" fill="{MUT}">{b}</text>' + buku(x, 82, "Buku A", p) + buku(x, 176, "Buku B", q)
    o += f'<g font-size="11.5" fill="{INK}"><rect x="14" y="260" width="12" height="12" rx="2" fill="{B}"/><text x="31" y="270">masih dipakai</text><rect x="134" y="260" width="12" height="12" rx="2" fill="{O}"/><text x="151" y="270">versi baru</text><rect x="234" y="260" width="12" height="12" rx="2" fill="#d9d5cb"/><text x="251" y="270">sudah dicoret</text><rect x="354" y="260" width="12" height="12" rx="2" fill="#fff" stroke="#cfcabf"/><text x="371" y="270">kosong</text></g>'
    return fig(f'<svg viewBox="0 0 520 280" role="img">{o}</svg>', "Gambar 4. Kenapa SSD harus bersih-bersih. Tiap kotak adalah satu halaman, dan aslinya satu buku berisi ratusan halaman.")


def skala_waktu():
    return '''<figure><table class="t"><thead><tr><th>Mengambil satu data dari</th><th>Waktu aslinya</th><th>Kalau diperlambat 10 juta kali</th></tr></thead>
<tbody><tr><td>RAM</td><td>sekitar 0,0001 milidetik</td><td><b>1 detik</b></td></tr><tr><td>SSD NVMe</td><td>sekitar 0,1 milidetik</td><td><b>17 menit</b></td></tr><tr><td>Hard disk</td><td>sekitar 10 milidetik</td><td><b>28 jam</b></td></tr></tbody></table>
<figcaption>Tabel 1. Waktu untuk sekali melompat, dibulatkan.</figcaption></figure>'''


def kurva_rx7():
    X = lambda s: 52 + s * 4.9
    Y = lambda v: 200 - v * .58
    g = "".join(f'<line x1="52" x2="493" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}"/><text x="45" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="11" fill="{MUT}">{v}</text>' for v in (0, 100, 200, 300))
    t = "".join(f'<text x="{X(s):.1f}" y="217" text-anchor="middle" font-size="11" fill="{MUT}">{s}</text>' for s in (0, 15, 30, 45, 60, 75, 90))
    s = f'''<svg viewBox="0 0 520 240" role="img">{g}{t}
<text x="52" y="14" font-size="11" fill="{MUT}">MB/detik</text><text x="493" y="234" text-anchor="end" font-size="11" fill="{MUT}">detik sejak mulai menulis</text>
<path d="M{X(0)} {Y(250)}H{X(36)}V{Y(0)}H{X(0)}z" fill="{B}" fill-opacity=".10"/><path d="M{X(36)} {Y(47)}H{X(90)}V{Y(0)}H{X(36)}z" fill="{O}" fill-opacity=".10"/>
<path d="M{X(0)} {Y(250)}H{X(36)}" stroke="{B}" stroke-width="2.5" stroke-linecap="round"/><path d="M{X(36)} {Y(250)}L{X(37)} {Y(47)}" stroke="{MUT}" stroke-width="1.5"/><path d="M{X(37)} {Y(47)}H{X(90)}" stroke="{O}" stroke-width="2.5" stroke-linecap="round"/>
<g font-size="12.5" fill="{INK}"><text x="{X(1.5)}" y="{Y(250) + 22}" font-weight="700">250 MB/detik</text><text x="{X(1.5)}" y="{Y(250) + 39}" fill="{MUT}">masuk ke cache</text>
<text x="{X(40)}" y="{Y(250) + 5}" font-weight="700">Detik ke-37: cache habis</text><text x="{X(40)}" y="{Y(250) + 22}" fill="{MUT}">sudah tertulis sekitar 9,5 GB</text>
<text x="{X(40)}" y="{Y(47) - 25}" font-weight="700" stroke="#fff" stroke-width="5" paint-order="stroke">47 MB/detik</text><text x="{X(40)}" y="{Y(47) - 9}" fill="{MUT}">kecepatan asli selnya</text></g></svg>'''
    return fig(s, "Gambar 5. Tes tulis RX7, Desember 2026. Garisnya rata-rata tiap bagian. Di bagian awal, angka sebenarnya naik turun antara 230 dan 285.")


def salin_50gb():
    k = 400 / 15  # px per menit
    a, b = 38 / 60 * k, (40.5 / .047) / 60 * k
    s = f'''<svg viewBox="0 0 520 132" role="img"><g font-size="12" fill="{INK}">
<text x="14" y="18">Kalau secepat awal terus</text><rect x="14" y="26" width="{200 / 60 * k:.1f}" height="20" rx="3" fill="{B}"/><text x="{14 + 200 / 60 * k + 8:.1f}" y="41" font-weight="700">3 menit 20 detik</text>
<text x="14" y="78">Kenyataannya</text><rect x="14" y="86" width="{a:.1f}" height="20" rx="3" fill="{B}"/><rect x="{14 + a + 2:.1f}" y="86" width="{b - 2:.1f}" height="20" rx="3" fill="{O}"/><text x="{14 + a + b + 8:.1f}" y="101" font-weight="700">15 menit</text></g>
<g font-size="11" fill="{MUT}"><text x="14" y="124">biru: 9,5 GB pertama, 38 detik</text><text x="200" y="124">oranye: 40,5 GB sisanya, 14 menit 22 detik</text></g></svg>'''
    return fig(s, "Gambar 6. Menyalin 50 GB ke RX7. Ini hitungan dari angka di Gambar 5, bukan hasil pengukuran.")


def jalur_converter():
    def baris(y, judul, lebar, warna, conv, hasil, ket):
        kotak = [(14, 74, "SSD RX7"), (126, 74, "Board"), (238, 90, conv), (366, 60, "Mac")]
        m = y + 34
        o = f'<text x="14" y="{y}" font-size="12.5" font-weight="700" fill="{INK}">{judul}</text>'
        for (x1, w1, _), (x2, _, _), l, c in zip(kotak, kotak[1:], (16, 16 if lebar > 8 else 4, lebar), (B, B if lebar > 8 else O, warna)):
            o += f'<rect x="{x1 + w1}" y="{m - l / 2}" width="{x2 - x1 - w1}" height="{l}" fill="{c}"/>'
        for x, w, n in kotak:
            o += f'<rect x="{x}" y="{m - 17}" width="{w}" height="34" rx="5" fill="#fff" stroke="#8a8578" stroke-width="1.3"/><text x="{x + w / 2}" y="{m + 4}" text-anchor="middle" font-size="11.5" fill="{INK}">{n}</text>'
        return o + f'<text x="438" y="{m - 1}" font-size="13" font-weight="700" fill="{INK}">{hasil}</text><text x="438" y="{m + 14}" font-size="11" fill="{MUT}">{ket}</text>'
    s = f'<svg viewBox="0 0 520 168" role="img">{baris(16, "Converter yang sehat: USB 3", 16, B, "Converter", "352", "MB/detik")}{baris(104, "Converter lama: turun ke USB 2.0", 4, O, "Converter", "28–35", "MB/detik")}</svg>'
    return fig(s, "Gambar 7. SSD, board, dan kabelnya sama. Hanya converternya yang beda. Angka 352 dari tes tulis 3 GB, jadi masih di dalam cache.")


def tabel_diagnosis():
    d = [("Mentok 30–40 MB/detik sejak awal", "Jalur turun ke USB 2.0", "Lihat kecepatan di Informasi Sistem, bagian USB. Ganti kabel atau converter."),
         ("Cepat dulu, lalu jatuh dan datar", "SLC cache habis", "Beri jeda, atau biarkan jalan pelan."),
         ("Pelan hanya untuk folder tertentu", "Filenya kecil-kecil", "Bungkus jadi satu zip dulu."),
         ("Makin lama makin pelan dari bulan ke bulan", "Hampir penuh, tanpa TRIM", "Kosongkan 20–25 persen."),
         ("Baca dan tulis turun bersama, SSD panas", "<i>Thermal throttling</i>", "Dinginkan, beri aliran udara."),
         ("Membaca tersendat atau gagal", "Sel aus, atau kabel bermasalah", "Salin isinya dulu, baru cari penyebabnya.")]
    r = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in d)
    return f'<figure><table class="t"><thead><tr><th>Yang kamu lihat</th><th>Kemungkinan sebab</th><th>Yang dilakukan</th></tr></thead><tbody>{r}</tbody></table><figcaption>Tabel 2. Menebak penyebab dari gejalanya.</figcaption></figure>'
