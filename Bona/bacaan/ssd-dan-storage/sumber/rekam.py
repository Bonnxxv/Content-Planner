"""Merekam bab lewat Gemini TTS, memakai tools/tts.py di projek Music (key tetap di sana).
Jalankan: python3 rekam.py 01 02 ...   Satu bab = satu permintaan. Jatah gratis 10 per hari, jadi bab yang sudah ada dilewati."""
import importlib.util, json, pathlib, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
SINI = pathlib.Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("tts", pathlib.Path.home() / "Documents/Music/tools/tts.py")
tts = importlib.util.module_from_spec(sp); sp.loader.exec_module(tts)
buka = urllib.request.urlopen
tts.urllib.request.urlopen = lambda r, timeout=0: buka(r, timeout=540)  # satu bab lebih lama dari batas 120 detik di tts.py
SUARA, MODEL, OUT = "Zubenelgenubi", "gemini-3.8-flash-tts", SINI / "mentah"


def satu(l):
    f = OUT / f"{l['id']}.wav"
    if f.exists(): return f"{f.name}: sudah ada"
    t = time.time(); d = tts.extract(tts.call(tts.payload(l, MODEL, SUARA), tts.load_key(), tries=3))
    assert d[:4] == b"RIFF"; f.write_bytes(d)
    return f"{f.name}: {(len(d) - 44) / 48000:.1f} detik suara, dibuat dalam {time.time() - t:.0f} detik"


OUT.mkdir(exist_ok=True)
pilih = [l for l in json.loads((SINI / "naskah.json").read_text()) if l["id"][:2] in sys.argv[1:]]
with ThreadPoolExecutor(3) as ex:
    for h in ex.map(satu, pilih): print(h, flush=True)
