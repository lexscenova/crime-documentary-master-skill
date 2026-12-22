# Research protocol and legal guardrails

## Source hierarchy (use in this order, log every source)
1. Court judgments, charge sheets, FIR summaries in official records, police and government releases, forensic or post-mortem findings reported from official documents.
2. Established news outlets with named reporters and dates, preferably two independent outlets agreeing.
3. Long-form interviews, podcasts and documentaries where the speaker is a direct participant or investigator.
4. Books and peer-reviewed or institutional case studies.
5. Social media, forums and unsourced videos: leads only, never the sole basis for a claim.

## Research passes (do all, in order)
- Pass 1, identity: confirm exact case name, year, place, people, and which similarly named cases to exclude.
- Pass 2, chronology: build `fact_timeline.md` with date, fact, status, sources, confidence for every event.
- Pass 3, people: role, age at the time, alive or dead, accused or convicted or acquitted or witness, and privacy risk per person.
- Pass 4, evidence: forensic findings, CCTV, call records, recovery, motive evidence, and what was actually proved in court versus argued.
- Pass 5, conflict hunt: actively search for contradictions, retractions, appeals, acquittals and later updates. Record them in `unknowns.md`.
- Pass 6, visuals and audio: list every photo, clip, map, document and sound the story needs, with origin and licence basis in `asset_log.csv` before downloading or generating anything.

## Language that keeps the video lawful and honest
- Say "accused", "alleged" or "police said" until a court has convicted. Say "convicted" only with the judgment. Report acquittal and appeal outcomes with the same prominence as arrest.
- Never name or show a minor victim or a sexual-offence victim, and never publish addresses, phone numbers or school names of private people.
- Do not present reconstruction, generated imagery or stock footage as real evidence. Label dramatisation on screen.
- Attribute contested claims to their maker in the narration itself, for example "the prosecution argued" or "the family believes".
- Graphic detail only where it proves a point the viewer needs. Warn before it, blur gore, and never use a real body image for shock or thumbnail clicks.
- News footage, channel clips, photos and music are copyrighted by default. Short, credited, transformative use for commentary may be defensible in some places and still draw a claim. Prefer own, generated, licensed or public-domain assets, keep clips minimal, and record the basis for every asset.
- Titles and thumbnails must not state an unproven motive, identity or guilt as fact.

## Stop conditions
- Stop and ask the user when sources disagree on identity of the victim or accused, when the case is sub judice and naming could prejudice a trial, or when the only visual source is graphic or clearly unlicensed.
