"""Mencocokkan rekaman dengan naskah memakai transkrip Whisper, lalu mencatat durasi dan waktu tiap subjudul ke waktu.json."""
import difflib, json, pathlib, re, sys, wave
import isi as M
from ucap import ucap, kata
S = pathlib.Path(__file__).resolve().parent
norm = lambda s: re.findall(r"[a-z]+", re.sub(r"\d+(?:\.\d{3})*", lambda m: " " + kata(int(m.group(0).replace(".", ""))) + " ", re.sub(r"<[^>]+>", " ", s.lower())).replace("-", " "))
W = json.loads((S / "waktu.json").read_text()) if (S / "waktu.json").exists() else {}
N = {x["id"]: x["text"] for x in json.loads((S / "naskah.json").read_text())}
for b in M.BAB:
    i = b["slug"]; tr = S / "mentah" / f"{i}.json"
    if not tr.exists() or (sys.argv[1:] and i[:2] not in sys.argv[1:]): continue
    with wave.open(str(S / "mentah" / f"{i}.wav")) as w: dur = len(w.readframes(w.getnframes())) / w.getframerate() / 2
    kt = json.loads(tr.read_text())["words"]
    dengar, asal = [], []
    for k, x in enumerate(kt):
        for y in norm(x["w"]): dengar.append(y); asal.append(k)
    nas = norm(N[i]); sm = difflib.SequenceMatcher(None, nas, dengar, autojunk=False)
    peta = {a + q: bb + q for a, bb, n in sm.get_matching_blocks() for q in range(n)}
    sub, pos = [], 0
    for jenis, t in b["isi"]:
        if jenis != "h": continue
        j = norm(ucap(t)); pos = next(p for p in range(pos, len(nas)) if nas[p:p + len(j)] == j and p > len(norm(ucap(b["judul"]))))
        c = next(((p, peta[p]) for p in range(pos, pos + 8) if p in peta), None)
        sub.append(round(max(0, kt[asal[c[1]]]["s"] - (c[0] - pos) * .35 - .15), 2)); pos += len(j)
    W[i] = {"durasi": round(dur, 2), "sub": sub}
    print(f"\n== {i}: {dur:.0f} dtk, cocok {sm.ratio():.1%}, kata terakhir {kt[-1]['e']:.1f}, subjudul {sub}")
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != "equal": print("  ", op, "| naskah:", " ".join(nas[a1:a2]), "| terdengar:", " ".join(dengar[b1:b2]))
(S / "waktu.json").write_text(json.dumps(W, indent=1))
