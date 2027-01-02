"""Membuat MP3 per bab dan satu file M4A lengkap dengan penanda bab. Volume disamakan, panjangnya tidak diubah."""
import json, pathlib, subprocess, tempfile
import isi as M
from concurrent.futures import ThreadPoolExecutor
S = pathlib.Path(__file__).resolve().parent; A = S.parent / "audio"
FF = str(pathlib.Path.home() / "Documents/Sava/Opus Clip Automation/.venv/bin/ffmpeg")
W = json.loads((S / "waktu.json").read_text()); VOL = "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100"
run = lambda *a: subprocess.run([FF, "-y", "-loglevel", "error", *map(str, a)], check=True)


def mp3(x):
    i, b = x
    run("-i", S / "mentah" / f"{b['slug']}.wav", "-af", VOL, "-ac", 1, "-b:a", "80k", "-metadata", f"title=Bab {i}. {b['judul']}", "-metadata", f"album={M.JUDUL}", "-metadata", f"track={i}/{len(M.BAB)}", A / f"{b['slug']}.mp3")


with ThreadPoolExecutor(4) as ex: list(ex.map(mp3, enumerate(M.BAB, 1)))
JEDA, t, meta = 1.2, 0.0, [";FFMETADATA1", f"title={M.JUDUL}", "genre=Audiobook"]
for i, b in enumerate(M.BAB, 1):
    d = W[b["slug"]]["durasi"] + JEDA
    meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(t * 1000)}", f"END={int((t + d) * 1000)}", f"title=Bab {i}. {b['judul']}"]; t += d
with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf8") as f:
    f.write("\n".join(meta)); f.flush()
    masuk = [y for b in M.BAB for y in ("-i", S / "mentah" / f"{b['slug']}.wav")]; n = len(M.BAB)
    flt = "".join(f"[{k}:a]{VOL},apad=pad_dur={JEDA}[a{k}];" for k in range(n)) + "".join(f"[a{k}]" for k in range(n)) + f"concat=n={n}:v=0:a=1[o]"
    run(*masuk, "-f", "ffmetadata", "-i", f.name, "-filter_complex", flt, "-map", "[o]", "-map_metadata", n, "-map_chapters", n, "-ac", 1, "-c:a", "aac", "-b:a", "80k", "-movflags", "+faststart", A / "00-lengkap.m4a")
print(f"total {t / 60:.1f} menit")
