# Studio projects

Ads, apps and websites made for companies, plus personal creative work.
Every client gets its own folder under `clients/`. Personal projects live under `personal/`.

## Project board

| Project | Folder | Type | Status | Next step |
|---|---|---|---|---|
| Fliki hype ad (30 s, 9:16) | `clients/fliki/ads/hype-ad-30s/` | Affiliate ad | Visuals done | Mix the final version with audio (`mix.py`), then post |
| "I Don't F With Keys" hook preview (25 s) | `personal/music/i-dont-f-with-keys/` | Music video teaser | Rendered locally | Check the two guessed lyric cues by ear |

Update this table every time a project starts, changes status or ships.

## Folder layout

```
clients/
  _template/     copy this to start a new client
  <client>/
    brief.md     who they are, goals, budget, deadlines
    brand.md     colors, fonts, logo, voice
    ads/         one folder per ad
    website/     site or app code, or a link to where it's built
    reports/     performance reports
personal/        your own creative work
docs/            how we work (workflow.md)
```

## Starting a new client

1. Copy `clients/_template/` to `clients/<client-name>/`.
2. Fill in `brief.md` and `brand.md`.
3. Add a row to the project board above.
4. Follow `docs/workflow.md`.

## Privacy note

This repository is **public**. Keep client files, unreleased music, likeness photos and anything
private out of git, or make the repository private first.
