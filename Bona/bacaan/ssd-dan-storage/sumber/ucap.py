"""Mengubah teks tampil menjadi teks yang dibacakan: angka, satuan, dan singkatan."""
import re
S = "nol satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas".split()


def kata(n):
    if n < 12: return S[n]
    if n < 20: return S[n - 10] + " belas"
    if n < 100: return S[n // 10] + " puluh" + (" " + S[n % 10] if n % 10 else "")
    if n < 200: return "seratus" + (" " + kata(n - 100) if n > 100 else "")
    if n < 1000: return S[n // 100] + " ratus" + (" " + kata(n % 100) if n % 100 else "")
    if n < 2000: return "seribu" + (" " + kata(n - 1000) if n > 1000 else "")
    return kata(n // 1000) + " ribu" + (" " + kata(n % 1000) if n % 1000 else "")


def angka(m):
    bulat, _, koma = m.group(0).partition(",")
    k = kata(int(bulat.replace(".", "")))
    return k + (" koma " + " ".join(S[int(c)] for c in koma) if koma else "")


def ucap(t):
    t = re.sub(r"\{[^|}]*\|([^}]*)\}", r"\1", t).replace("*", "")
    t = t.replace("USB 2.0", "USB dua titik nol").replace("RX7", "R X tujuh").replace("P1,", "P satu,").replace("NVMe", "N V M E")
    for a, b in (("MB/detik", "megabyte per detik"), (r"\bMB\b", "megabyte"), (r"\bGB\b", "gigabyte"), (r"\bTB\b", "terabyte"), (r"\bKB\b", "kilobyte"), (r"\bSATA\b", "Sata")):
        t = re.sub(a, b, t)
    t = re.sub(r"\bke-(\d+)", lambda m: "ke" + kata(int(m.group(1))), t)
    t = re.sub(r"\d+(?:\.\d{3})*(?:,\d+)?", angka, t)
    assert not re.search(r"[\d{}|]", t), t
    return t


def naskah(no, bab):
    """Satu teks per bab. Judul dan subjudul ikut dibacakan supaya mudah diikuti."""
    out = [f"Bab {kata(no)}. {ucap(bab['judul'])}. <long pause>"]
    for jenis, isi in bab["isi"]:
        if jenis == "h":
            j = ucap(isi)
            out.append(f"<long pause> {j}{'' if j[-1] in '?!.' else '.'} <short pause>")
        elif jenis == "p":
            out.append(ucap(isi))
    return "\n\n".join(out).replace("<long pause>\n\n<long pause>", "<long pause>\n\n")


if __name__ == "__main__":
    import json, pathlib, isi as M
    d = [{"id": b["slug"], "text": naskah(i, b), "style": "casual, friendly, unhurried storytelling"} for i, b in enumerate(M.BAB, 1)]
    pathlib.Path(__file__).with_name("naskah.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
    for x in d: print(x["id"], len(x["text"].split()), "kata", len(x["text"].encode()), "byte")
