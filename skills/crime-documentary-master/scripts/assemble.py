#!/usr/bin/env python3
"""Assemble a documentary rough/final cut from timeline.json with ffmpeg.

Each shot visual may be a still image (held with a slow zoom) or a video clip
(trimmed/looped to the shot length). Shots are normalised to the timeline
width/height/fps, concatenated, then narration is laid over the full cut and
optional music is mixed under it. Optional .srt subtitles are burned in.
This renders the edit; creative choices live in timeline.json, not here.

Usage: assemble.py timeline.json --out render.mp4 [--no-zoom] [--draft]
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path

IMG = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed:\n" + " ".join(cmd) + "\n" + r.stderr[-3000:])

def main():
    p = argparse.ArgumentParser()
    p.add_argument("timeline"); p.add_argument("--out", required=True)
    p.add_argument("--no-zoom", action="store_true")
    p.add_argument("--draft", action="store_true", help="half resolution, faster preset")
    a = p.parse_args()
    tp = Path(a.timeline).resolve(); base = tp.parent
    d = json.loads(tp.read_text(encoding="utf-8"))
    w, h, fps = int(d.get("width", 1920)), int(d.get("height", 1080)), int(d.get("fps", 30))
    if a.draft: w, h = w//2//2*2, h//2//2*2
    shots = d["shots"]
    with tempfile.TemporaryDirectory() as td:
        td = Path(td); parts = []
        for i, s in enumerate(shots):
            dur = float(s["end"]) - float(s["start"])
            vis = (base/s["visual"]).resolve()
            out = td/f"part{i:04d}.mp4"; parts.append(out)
            scale = (f"scale={w}:{h}:force_original_aspect_ratio=increase,"
                     f"crop={w}:{h},fps={fps},format=yuv420p")
            if vis.suffix.lower() in IMG:
                vf = scale
                if not a.no_zoom:
                    frames = max(2, int(dur*fps))
                    vf = (f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
                          f"zoompan=z='min(zoom+0.0008,1.12)':d={frames}:s={w}x{h}:fps={fps},format=yuv420p")
                run(["ffmpeg","-y","-loop","1","-i",str(vis),"-t",f"{dur:.3f}",
                     "-vf",vf,"-an","-c:v","libx264","-preset","veryfast" if a.draft else "medium",
                     "-crf","23",str(out)])
            else:
                run(["ffmpeg","-y","-stream_loop","-1","-i",str(vis),"-t",f"{dur:.3f}",
                     "-vf",scale,"-an","-c:v","libx264","-preset","veryfast" if a.draft else "medium",
                     "-crf","23",str(out)])
        lst = td/"list.txt"
        lst.write_text("".join(f"file '{x}'\n" for x in parts))
        silent = td/"silent.mp4"
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(lst),"-c","copy",str(silent)])
        total = float(shots[-1]["end"]) - float(shots[0]["start"])
        cmd = ["ffmpeg","-y","-i",str(silent)]
        filters, amap = [], None
        narr, music = d.get("narration"), d.get("music")
        idx = 1
        if narr:
            cmd += ["-i", str((base/narr).resolve())]; nidx = idx; idx += 1
        if music:
            cmd += ["-stream_loop","-1","-i", str((base/music).resolve())]; midx = idx; idx += 1
        if narr and music:
            vol = float(d.get("music_volume", 0.12))
            filters.append(f"[{nidx}:a]aresample=48000[narr];[{midx}:a]aresample=48000,volume={vol}[mus];"
                           f"[narr][mus]amix=inputs=2:duration=first:dropout_transition=2,"
                           f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
            amap = "[aout]"
        elif narr:
            filters.append(f"[{nidx}:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"); amap = "[aout]"
        elif music:
            filters.append(f"[{midx}:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"); amap = "[aout]"
        vf = None
        if d.get("subtitles"):
            srt = str((base/d["subtitles"]).resolve()).replace("\\","/").replace(":","\\:").replace("'","\\'")
            vf = f"subtitles='{srt}':force_style='FontSize=22,PrimaryColour=&HFFFFFF,OutlineColour=&H80000000,BorderStyle=1,Outline=2,MarginV=36'"
        if filters: cmd += ["-filter_complex", ";".join(filters)]
        if vf: cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23"]
        else: cmd += ["-c:v", "copy"]
        cmd += ["-map", "0:v"]
        if amap: cmd += ["-map", amap, "-c:a", "aac", "-b:a", "192k"]
        cmd += ["-t", f"{total:.3f}", "-movflags", "+faststart", str(Path(a.out).resolve())]
        run(cmd)
    print(a.out)
    return 0
if __name__ == "__main__":
    sys.exit(main())
