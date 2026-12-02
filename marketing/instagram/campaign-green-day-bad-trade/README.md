# Green day, bad trade.

Blotter's launch campaign for Instagram and TikTok, 3 to 20 December 2026. English.
A trade is good or bad before you know the result: the campaign takes on the green-screenshot culture of trading social media,
without naming anyone, and points to the journal that measures discipline instead of the balance.

| Folder / file | What it is |
|---|---|
| `campaign.md` | The idea, manifesto, message system, verdicts, rollout and day-by-day calendar, mechanics, community playbook, measurement, guardrails |
| `captions.md` | Captions and hashtags for every feed post and reel, Instagram and TikTok |
| `feed/` | 12 feed posts, 1080 × 1440 PNG (F02 and F10 are carousels), each with its HTML source |
| `stories/` | 5 Story sets, 20 frames, 1080 × 1920 PNG, and `README.md` with sticker placement |
| `reels/` | 7 reels, 1080 × 1920 MP4 (R5 to R8 with sound and silent), and `scripts.md` with storyboards and the founder video script |
| `overviews/` | every carousel and Story set side by side, for review |
| `feed-preview/campaign-grid.png` | the profile grid after the campaign, newest first |
| `source/` | `assets.py` (feed and Story copy and layout), `campaign.css`, `build.py`, `reels/` (reel timelines), `reels.py`, `sound.py` (soundtrack), `quiz_data.py` (R8's chart data) |

## Rebuild

```bash
cd marketing/instagram/campaign-green-day-bad-trade/source
python3 build.py           # feed posts, Stories, overviews, grid
python3 quiz_data.py       # R8's candles, only if you change the charts
python3 reels.py           # all reels (needs ffmpeg, numpy, scipy), about seven minutes
python3 reels.py --stills r1 4.5 10   # check single frames before a full render
```

It uses the brand files of the base batch (`../source/styles.css`, the screenshots in `../source/assets/screens/`).

After the campaign the 15 base posts start on 21 December, see `../content-plan.md`.
