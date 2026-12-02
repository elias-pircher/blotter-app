# Blotter · Instagram

The launch campaign "Green day, bad trade." (`campaign-green-day-bad-trade/`, 3 to 20 December) and, after it,
the first batch of 15 Instagram posts for Blotter, in the "Night desk" design.

| Folder / file | What it is |
|---|---|
| `campaign-green-day-bad-trade/` | The launch campaign: strategy, 12 feed posts, 20 Story frames, 7 reels (plus a founder script), captions. See its README |
| `explainers/` | Four explainer carousels: what Blotter does, Blotter vs. the usual setup, 5 reasons, which plan. Three get pinned. See its README |
| `posts/post-XX/` | The exports, 1080 × 1440 PNG. Singles are one file, carousels are numbered `-01`, `-02` … |
| `posts/post-XX/source/` | The editable source of every slide (HTML, styled by `source/styles.css`) |
| `carousels/` | Each carousel's slides side by side, for review |
| `feed-preview/` | The profile grid after 15 posts and after the first 9, newest first |
| `content-plan.md` | Calendar, feed rhythm and all 15 posts with objective, copy, concept, layout, colour, type and visuals |
| `captions.md` | Captions, CTAs and hashtags, ready to paste |
| `brand-guidelines.md` | Colours, type, layout, components, voice and content rules |
| `source/` | `slides.py` (all copy and layouts), `styles.css`, `build.py`, the screenshots in `assets/screens/` and the capture kit |

## Rebuild

```bash
pip install playwright pillow && python3 -m playwright install chromium
cd marketing/instagram/source
python3 build.py          # every post, the carousel overviews and the feed preview
python3 build.py 5 12     # only posts 5 and 12
```

Edit copy and layout in `source/slides.py`; an HTML file in `posts/post-XX/source/` can be opened in a browser to check a slide, but the next build overwrites it.

## New screenshots

The product screens come from the real journal in this repository, run locally with sample data and a stand-in for Supabase.
Nothing touches a real account. When the interface changes:

```bash
cd marketing/instagram/source/capture
python3 capture.py /tmp/blotter-raw              # raw captures, about five minutes
python3 crop.py /tmp/blotter-raw ../assets/screens
cd .. && python3 build.py
```

`capture.py` builds a local page from `app/(journal)/app/markup.en.js`, `app/(journal)/journal.css`, `public/fonts` and
`public/journal/journal.en.js`, loads the sample month (`sample_data.py`, `sample_charts.py`), imports synthetic one-minute
candles through the app's own import dialog (`sample_prices.py`), plays a backtest session and two demo prop sessions, and saves the screens.
Crop boxes live in `crop.py`. All numbers in these screens are sample data, and the posts say so.
