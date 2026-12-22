---
name: crime-documentary-master
description: Make a cinematic crime documentary, true crime video, case study documentary, Hindi documentary, Hinglish documentary or AI video documentary from a real case. Use when the user asks for a crime documentary, true-crime case study video, forensic case video, serial killer documentary, court case documentary, or a documentary like Trial 6. Researches primary sources, writes a retention script, directs AI video clips scene by scene to match narration exactly, and passes legal and technical quality gates.
license: MIT
---

# Crime Documentary Master — Crime Videography Skill

By **Lex Scenova**. This skill makes a finished documentary the Trial 6 way:
research first, script approved, then every narration line directed as a moving
video scene that shows exactly what the voice is saying.

## Non-negotiable rules (learned in Trials 1–6)

1. **Length follows the case.** Never cut material facts, evidence, people,
   twists, court proceedings or open questions to hit a runtime. Chapters for
   long cases. A Short is an extra, never a replacement.
2. **Cinematic film, never slides.** No still card held under narration, no
   bullet or full-sentence text cards, no presentation layouts. New visual
   every 3–7 seconds. Sound-off test: if it reads as a presentation, rebuild.
3. **No still images as shots.** Every shot is a moving video clip: AI video
   directed like a film scene, real news video, or licensed stock video.
   Stills only for a real photograph itself or evidence documents inside a
   moving scene.
4. **Semantic match, every second.** The screen shows the correct related
   visual for the exact words being spoken. Birth place = that place.
   Children = family/children. Chit fund = money/ledger work. House work =
   domestic work at home. Temple only on temple lines, fingerprint/lab only
   on forensic lines, court only on court lines. A beautiful but unrelated
   shot is a wrong shot.
5. **Director thinking.** For each line write who, where, doing what, object
   movement, camera movement. Examples: "her birth year is not certain" →
   village birth, father holding newborn; "many profiles write 1970" →
   policeman highlighting date of birth in the accused profile; "jewellery
   identification again" → person identifying jewellery before a policeman.
6. **Clip fits narration exactly.** Every clip is generated/trimmed to the
   exact measured duration of its narration line — neither extra long nor
   extra short. Cut lands when the voice moves to the next line, never before,
   never after.
7. **Cinematic authentic transitions** between clips: match cuts, motivated
   dissolves, light/movement transitions, sound bridges. No cheap slide
   transitions. Transition lives inside the clip duration so audio fit holds.
8. **One use only.** Every image and clip is used exactly once in the whole
   video. Asset-log audit must show max use count 1, zero repeats.
9. **No 2D animation.** No flat cartoon scenes. Photoreal/cinematic scenes
   with depth, light, character action and moving objects. Maps, timelines,
   document highlights and typing effects are evidence graphics over scenes.
10. **Real first priority.** Real image if available, real news video if
    available (short credited excerpts for commentary, source/date logged),
    licensed free-source stock next, AI video where nothing real fits. Log
    every asset's source, licence/basis and attribution.
11. **English/Hinglish screen text only.** Lower thirds, chapters, maps,
    labels, thumbnail: English, Hinglish Roman allowed, zero Devanagari even
    with Hindi narration. **No burned-in subtitle strip**; subtitles are a
    separate file only.
12. **Audio never cuts.** No clipped words, gaps or level drops at chunk
    joins or pauses. Avoid dynamic loudnorm pumping; crossfade joins, gentle
    compression, linear gain, limiter, loudness near −14 LUFS. Listen-check
    joins and random points across the full duration.
13. **Two whole-video QC passes.** Watch the full film against the narration
    transcript shot by shot, list every mismatch, fix, watch again, resolve
    again. Only then deliver.
14. **Trial/version folders A–Z.** Keep a record per version: what the user
    changed, issue, what changed, what was added, files, QC, verdict. Never
    overwrite a previous version.

## Gated pipeline

Eight stages, in order: brief → research → outline → script → asset plan →
narration and visuals → timeline assembly → QC and delivery. Never skip
research to reach the script faster. A claim without a source id does not
enter the script. Get approval on outline and final script before full
narration. A stage is done only when its file exists and its check passed.

### Brief
Case name, year, place, user details as leads to verify, not facts. Language
(Hindi/English/Hinglish), format 16:9 and/or 9:16, style reference, audience,
platform. Default: Hindi narration, length by case, 16:9 long form plus
optional Short, approval gates at outline and script. Scaffold with
`scripts/scaffold_project.py`, record decisions in `00_brief.md`.

### Research
Read `references/research-and-law.md` first. Court/police/official first, then
established news, interviews, podcasts, books, long-form video. Open strongest
sources in full; snippets never support a claim. Log `source_log.csv`, build
`fact_timeline.md` (proven/alleged/disputed/unknown per event), hunt
contradictions — acquittal, appeal, retraction, correction — in `unknowns.md`.
Separate proved in court from argued, suspected or believed, in wording too.

### Script
Read `references/script-and-visuals.md`. Outline first: cold-open hook inside
30 seconds, open loop, acts, chapters, closing line. Full script as shot table
with narration line, on-screen English text, director scene description and
source ids. One idea per sentence, dates/places on screen at jumps,
pronunciation list at the end. Retention beat every 45–90 seconds, breathing
room after victim names, verdicts and heavy evidence.

### Visuals and narration
Continuity sheet first: recurring people as silhouettes/back views, places,
era, clothing, props, palette. Never generate a photoreal real victim,
accused or private person as that person; real accused photo only blurred/
blacked per rules, source logged, once. Disclaimer on black screen, English
typing effect in sync with voice. Names/aliases appear one by one in sync,
e.g. on a police case file. Places shown with English names in sync.
Narration in chunks, measured with ffprobe, timings from real audio. Sample
voice first. Music licensed/public-domain/generated, under narration, out
for names/verdicts/warnings.

### Assembly and QC
Read `references/production-and-qc.md`. `timeline.json` is the single source
of truth; run `scripts/validate_timeline.py` before every render; draft with
`scripts/assemble.py`, watch it, then final 1920×1080 H.264/AAC. Gates:
research, legal, script, rough cut, final technical, plus semantic-match,
one-use, clip-fit, transition, no-2D, no-subtitle-strip and audio-cut checks.
Block delivery on wrong identity, unproven guilt as fact, victim/minor
identification, unlicensed hero footage, or narration contradicting sources.

### Delivery
Video, script, source log, asset log, subtitles file, chapters, thumbnail,
publish pack (titles, description with sources and content warning, tags),
trial record. Publish nothing without exact approval of title, description,
thumbnail and video. Report honestly what is verified, reconstructed, licence
risk, and what could not be confirmed — including generation limits. Never
claim true AI clips for animated stills.

## Reference format
Anchor-led true-crime energy, proof-footage feel, evidence close-ups, maps,
English name/date lower thirds, fast visual changes, clear chapters; layered
scene storytelling; programmatic motion graphics, animated maps/timelines/
callouts, kinetic English labels, map/document zooms. Copy format only, never
footage, photos, text or music. Muted teal/amber or cool slate grade,
restrained lower thirds, understated score.

## Credits
Original synthesis by Lex Scenova from six production trials. Visual directing
structure adapted in original wording from smixs/visual-skills (CC BY 4.0).
Other public projects informed structure only; no code or text copied. See
README for the full inspiration list and licences.
