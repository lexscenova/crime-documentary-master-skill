#!/usr/bin/env python3
"""Scaffold a crime-documentary project with evidence-first working files.

Usage:
  scaffold_project.py --case "Case Name" --year 2024 [--root DIR] [--language hi]
Creates <root>/<case-slug>-<year>/ with stage folders and starter files.
Never overwrites existing files.
"""
import argparse, re, sys
from pathlib import Path

FOLDERS = ["01_research/sources", "01_research/notes", "02_script",
           "03_assets/archival", "03_assets/generated", "03_assets/audio",
           "03_assets/music_sfx", "04_timeline", "05_renders", "06_publish"]
FILES = {
 "00_brief.md": "# Brief\n\n- Case:\n- Year:\n- Language (Hindi/English/Hinglish):\n- Duration preference (optional, final length follows the case; never cut material to shorten):\n- Format (16:9 long / 9:16 short / both):\n- Style reference channel:\n- Audience:\n- Deadline:\n- Must include:\n- Must avoid:\n- User supplied facts (treat as leads, verify each):\n",
 "01_research/fact_timeline.md": "# Fact timeline (evidence before claims)\n\n| Date/time | Fact | Status (proven/alleged/disputed/unknown) | Source(s) | Confidence |\n|---|---|---|---|---|\n",
 "01_research/source_log.csv": "id,title,publisher,url,date_published,date_accessed,type,tier,used_for,licence_or_basis,attribution_text\n",
 "01_research/unknowns.md": "# Disputed and unknown facts\n\n- Question:\n  - What sources say:\n  - How the script will phrase it (never state as proven):\n",
 "02_script/script.md": "# Script\n\n## Hook (0:00-0:30)\n\n## Act 1 - The world before\n\n## Act 2 - The crime and investigation\n\n## Act 3 - Court, outcome, open questions\n\n## Closing\n",
 "03_assets/asset_log.csv": "asset_id,file,kind,origin,source_url,licence_or_basis,attribution,people_shown,graphic_risk,approved\n",
 "04_timeline/timeline.json": '{\n  "title": "",\n  "width": 1920,\n  "height": 1080,\n  "fps": 30,\n  "narration": "../03_assets/audio/narration.wav",\n  "music": null,\n  "music_volume": 0.12,\n  "subtitles": null,\n  "shots": [\n    {"id": "S001", "visual": "../03_assets/generated/S001.png", "start": 0.0, "end": 5.0, "narration_text": "", "on_screen_text": "", "transition": "cut", "asset_id": ""}\n  ]\n}\n',
 "05_renders/qc_checklist.md": "# Final QC\n\n- [ ] Every factual claim traces to source_log\n- [ ] Accused vs convicted language correct\n- [ ] Victim/minor privacy protected\n- [ ] Every asset has licence/attribution in asset_log\n- [ ] Narration matches subtitles\n- [ ] Loudness and captions checked on phone speaker\n- [ ] Thumbnail/title do not claim unproven facts\n",
 "06_publish/publish_pack.md": "# Publish pack (do not publish without user approval of exact copy)\n\n- Title options:\n- Description with sources and content warning:\n- Tags:\n- Chapters:\n- Pinned comment:\n",
}
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "case"
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--case", required=True); p.add_argument("--year", required=True)
    p.add_argument("--root", default=str(Path.home()/"workspace/crime-documentaries"))
    p.add_argument("--language", default="")
    a = p.parse_args()
    proj = Path(a.root) / f"{slug(a.case)}-{a.year}"
    created = []
    for f in FOLDERS:
        (proj/f).mkdir(parents=True, exist_ok=True)
    for rel, text in FILES.items():
        dest = proj/rel
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if rel == "00_brief.md":
            text = text.replace("- Case:\n", f"- Case: {a.case}\n").replace("- Year:\n", f"- Year: {a.year}\n")
            if a.language:
                text = text.replace("Language (Hindi/English/Hinglish):", f"Language (Hindi/English/Hinglish): {a.language}")
        dest.write_text(text, encoding="utf-8"); created.append(str(dest))
    print(proj)
    for c in created: print("created", c)
    if not created: print("already scaffolded, nothing overwritten")
    return 0
if __name__ == "__main__":
    sys.exit(main())
