"""Rakit tiktok.mp4 (1080x1920, 30 fps, H.264) dari plan.json + overlay/: zoom pelan per foto, transisi silang 0,4 dtk."""
import json, subprocess, pathlib, tempfile
H = pathlib.Path(__file__).resolve().parent
plan = json.loads((H / "plan.json").read_text())
FPS, X = 30, 0.4
tmp = pathlib.Path(tempfile.mkdtemp())
segs = []
for i, s in enumerate(plan, 1):
    d, ov, out = s["durasi"], H / f"overlay/o{i:02d}.png", tmp / f"s{i:02d}.mp4"
    n = round(d * FPS)
    if s["foto"]:
        src = ["-loop", "1", "-framerate", str(FPS), "-t", str(d), "-i", str(H / "edit" / s["foto"])]
        z = 0.06 if i % 2 else -0.06
        zexpr = f"1+{abs(z)}*on/{n}" if z > 0 else f"1+{abs(z)}-{abs(z)}*on/{n}"
        fc = (f"[0]zoompan=z='{zexpr}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=2160x3840:fps={FPS},"
              f"scale=1080:1920:flags=lanczos[b];[b][1]overlay=format=auto,format=yuv420p")
    else:
        src = ["-f", "lavfi", "-t", str(d), "-i", f"color=c=#FBF4EC:s=1080x1920:r={FPS}"]
        fc = "[0][1]overlay=format=auto,format=yuv420p"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-loop", "1", "-framerate", str(FPS), "-t", str(d), "-i", str(ov),
                    "-filter_complex", fc, "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(out)], check=True)
    segs.append((out, d))
# xfade berantai
inp, fc, prev, t = [], [], "[0:v]", 0.0
for k, (p, d) in enumerate(segs):
    inp += ["-i", str(p)]
for k in range(1, len(segs)):
    t += segs[k - 1][1] - X
    lab = f"[v{k}]"
    fc.append(f"{prev}[{k}:v]xfade=transition=fade:duration={X}:offset={t:.3f}{lab}")
    prev = lab
total = sum(d for _, d in segs) - X * (len(segs) - 1)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo",
                "-filter_complex", ";".join(fc), "-map", prev, "-map", f"{len(segs)}:a", "-c:v", "libx264", "-crf", "17",
                "-preset", "slow", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "128k", "-shortest",
                "-movflags", "+faststart", str(H / "tiktok.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", str(H / "tiktok.mp4"), "-frames:v", "1", "-q:v", "2", str(H / "cover.jpg")], check=True)
print(f"tiktok.mp4 {total:.1f} dtk")
