"""Transkrip lokal (Whisper dari projek Ai Video Maker). Audio dipotong di jeda, paling panjang 27 detik, supaya transkripnya tidak ngawur."""
import json, os, pathlib, sys, wave
AV = pathlib.Path.home() / "Documents/Ai Video Maker/scripts"; sys.path.insert(0, str(AV))
import _env
_env.ensure_backend_python("mlx_audio")
import numpy as np
from mlx_audio.stt.utils import load
S = pathlib.Path(__file__).resolve().parent / "mentah"; m = load(_env.cfg("WHISPER_MODEL_DIR")); tmp = S / "_potong.wav"
for f in sorted(S.glob("0*.wav")):
    o = f.with_suffix(".json")
    if f.stem[:2] not in sys.argv[1:] or (o.exists() and json.loads(o.read_text()).get("potong")): continue
    with wave.open(str(f)) as w: sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    h = sr // 50; e = np.sqrt((a[:len(a) // h * h].reshape(-1, h).astype(float) ** 2).mean(1)); e = np.convolve(e, np.ones(13) / 13, "same")  # rata-rata 0,26 detik
    i, kata = 0, []
    while i < len(e):
        j = len(e) if len(e) - i <= 27 * 50 else i + 15 * 50 + int(e[i + 15 * 50:i + 27 * 50].argmin())
        with wave.open(str(tmp), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a[i * h:j * h if j < len(e) else len(a)].tobytes())
        r = m.generate(str(tmp), language="id", word_timestamps=True); seg = r.segments if hasattr(r, "segments") else r["segments"]
        kata += [{"w": x["word"].strip(), "s": round(float(x["start"]) + i / 50, 2), "e": round(float(x["end"]) + i / 50, 2)} for s in seg for x in (s.get("words") or [])]
        i = j
    o.write_text(json.dumps({"potong": True, "words": kata}, ensure_ascii=False)); print(f.name, len(kata), "kata", flush=True)
tmp.unlink(missing_ok=True)
