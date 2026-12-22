# Crime Documentary Master — Crime Videography Skill

**Make a cinematic true-crime documentary like Trial 6, every time.**

By **Lex Scenova** — Intelligence for Every Scene.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-blue.svg)](skills/crime-documentary-master/SKILL.md)

A production skill for AI agents (Muse and Agent Skills compatible tools) that
turns a real crime case into a finished documentary video: primary-source
research, retention script, director-style AI video clips matched line by line
to the narration, exact clip-to-audio fit, cinematic transitions, and two
whole-video quality passes. Built and refined over six full production trials
on the Cyanide Mallika case — every rule below was earned by a real mistake
and a real fix.

## What it does

- Researches the case court/police/official first, with source log, fact
  timeline (proven / alleged / disputed / unknown) and contradiction hunt
- Writes a cold-open, chaptered documentary script; length follows the case,
  never cut short
- Directs every narration line as a moving video scene showing exactly what
  the voice says — real image/news first, licensed stock next, AI video where
  nothing real fits
- Fits every clip to its narration audio exactly, neither long nor short,
  with cinematic authentic transitions
- Delivers video, script, source log, asset log, subtitles file, chapters,
  thumbnail and publish pack — nothing publishes without your exact approval

## The Trial 6 rules

1. Cinematic film, never slides. No still-image shots.
2. Semantic match every second — birth place shows that place, children show
   family, chit fund shows money/ledger, house work shows domestic work.
3. One use only per image/clip. No repeats.
4. No 2D animation. Photoreal scenes, character action, moving objects.
5. English/Hinglish on-screen text, no burned-in subtitle strip.
6. Audio never cuts. Two whole-video QC passes before delivery.

Full rules: [`skills/crime-documentary-master/SKILL.md`](skills/crime-documentary-master/SKILL.md)
Trial lessons: [`trial-history/`](skills/crime-documentary-master/trial-history/)

## Install

### Muse (custom skill)

1. Download or clone this repository.
2. Copy the skill folder into your Muse custom skills directory:

   ```bash
   cp -r skills/crime-documentary-master ~/workspace/custom-skills/
   ```

3. Ask Muse: *"Make a crime documentary on [case name, year, place]"* — the
   skill triggers on crime documentary, true crime video, case study
   documentary, Hindi/Hinglish documentary and AI video documentary requests.

### Agent Skills tools (Claude Code, Cursor, Codex, Gemini CLI, Copilot…)

This repo follows the open Agent Skills `SKILL.md` format, so the Skills CLI
can install it from GitHub:

```bash
npx skills add lexscenova/crime-documentary-master-skill
# or only this skill:
npx skills add lexscenova/crime-documentary-master-skill --skill crime-documentary-master
```

Or copy `skills/crime-documentary-master/` by hand into your agent's skills
folder (`.claude/skills/` for Claude Code, `.agents/skills/` for Codex/Cursor).

> Note: the skill is instructions plus helper scripts. Video, voice and image
> generation use whatever tools your agent environment provides; the skill
> tells the agent to report generation limits honestly instead of faking clips.

## Usage examples

- "Make a documentary case study on Cyanide Mallika, Karnataka, 1999–2007."
- "Hindi true crime documentary banao is case par, length case ke hisaab se."
- "Turn this court case into a cinematic documentary video with English screen text."

## Repository layout

```
skills/crime-documentary-master/
  SKILL.md            # the skill (frontmatter + full rules)
  skill.yaml          # Muse custom-skill metadata
  references/         # research & law, script & visuals, production & QC
  scripts/            # scaffold_project.py, validate_timeline.py, assemble.py
  examples/           # Trial 6 worked example
  trial-history/      # Trials 1–6: issue, change, addition, verdict
```

## Requirements

- An agent that reads `SKILL.md` skills (Muse, or Agent Skills compatible)
- Python 3 and ffmpeg for the helper scripts
- Web search, text-to-speech and video/image generation tools in your agent
  environment for full production

## Licence and credits

MIT — see [LICENSE](LICENSE). The skill text and scripts are original work by
Lex Scenova. Visual directing structure adapted in original wording from
[smixs/visual-skills](https://github.com/smixs/visual-skills) (CC BY 4.0).
Structure ideas were also informed by public projects including
cinematic-skill, open-higgsfield, ai-media-router, voicebox,
Claude-Video-Skills, vercel-labs/skills, obra/superpowers and rea-video; no
code or text was copied from them, and their material is not included here.
Reference channels' footage, photos, text and music are never included or
copied — format only.

## Topics

`claude-skill` `agent-skills` `true-crime` `crime-documentary` `documentary`
`ai-video` `video-generation` `hindi-documentary` `forensic-science` `muse`
