#!/usr/bin/env python3
"""Validate a documentary timeline.json before rendering.

Checks: shots sorted, no gaps/overlaps beyond 0.05s, positive durations,
visual files exist, narration exists, every shot has narration or on-screen
text, and (if asset_log.csv sits beside ../03_assets) asset_ids are logged.
Exit 0 = ready, 1 = problems listed. Warnings do not fail.
"""
import argparse, csv, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(); p.add_argument("timeline")
    a = p.parse_args()
    tp = Path(a.timeline).resolve()
    data = json.loads(tp.read_text(encoding="utf-8"))
    base = tp.parent
    errors, warnings = [], []
    shots = data.get("shots") or []
    if not shots: errors.append("no shots")
    prev_end = 0.0
    for i, s in enumerate(shots):
        sid = s.get("id", f"shot{i+1}")
        start, end = float(s.get("start", -1)), float(s.get("end", -1))
        if end <= start: errors.append(f"{sid}: end must be after start")
        if i == 0 and abs(start) > 0.05: warnings.append(f"{sid}: timeline does not start at 0")
        if i and start < prev_end - 0.05: errors.append(f"{sid}: overlaps previous shot by {prev_end-start:.2f}s")
        if i and start > prev_end + 0.05: warnings.append(f"{sid}: gap of {start-prev_end:.2f}s before this shot")
        if end - start > 20: warnings.append(f"{sid}: {end-start:.1f}s on one visual, consider a cutaway")
        vis = s.get("visual", "")
        if not vis or not (base/vis).exists(): errors.append(f"{sid}: visual missing: {vis}")
        if not (s.get("narration_text") or s.get("on_screen_text")):
            warnings.append(f"{sid}: no narration_text or on_screen_text")
        prev_end = max(prev_end, end)
    narr = data.get("narration")
    if narr and not (base/narr).exists(): errors.append(f"narration missing: {narr}")
    if not narr: warnings.append("no narration track set")
    for key in ("music", "subtitles"):
        v = data.get(key)
        if v and not (base/v).exists(): errors.append(f"{key} missing: {v}")
    log = base.parent/"03_assets/asset_log.csv"
    if log.exists():
        with log.open(newline="", encoding="utf-8") as fh:
            logged = {r.get("asset_id","") for r in csv.DictReader(fh)}
        for s in shots:
            aid = s.get("asset_id", "")
            if aid and aid not in logged:
                errors.append(f"{s.get('id')}: asset_id {aid} not in asset_log.csv (licence unrecorded)")
            if not aid:
                warnings.append(f"{s.get('id')}: no asset_id, licence cannot be traced")
    total = prev_end
    words = sum(len((s.get("narration_text") or "").split()) for s in shots)
    if total and words:
        wpm = words/(total/60)
        if wpm > 175: warnings.append(f"narration density {wpm:.0f} wpm is fast for documentary (aim 120-160)")
        if wpm < 90: warnings.append(f"narration density {wpm:.0f} wpm is slow, check for dead air")
    for e in errors: print("ERROR", e)
    for w in warnings: print("WARN ", w)
    print(f"shots={len(shots)} duration={total:.1f}s narration_words={words} errors={len(errors)} warnings={len(warnings)}")
    return 1 if errors else 0
if __name__ == "__main__":
    sys.exit(main())
