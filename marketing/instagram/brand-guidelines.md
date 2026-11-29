# Blotter on Instagram · Brand guidelines

## The idea: Night desk

A blotter is the pad on a trader's desk where every trade gets written down. Blotter's Instagram looks like that desk at night:
a night-blue surface, steel-blue light, white paper, and colour only where a trade ended.

Three rules carry the whole look:

1. **Night blue is the ground.** Every post starts on #061222.
2. **Steel blue is the light.** Frames, rules, accents and the logo come from the blue scale.
3. **Colour means an outcome.** Green is a take profit, red a stop loss, grey a break even. Nowhere else.

What we never use: gradients, glass or blur, glows, letter-spaced capitals, emojis, stock photos, lifestyle imagery, rockets, money, profit screenshots.

## Logo

Three rising candles in #447794, #7FA9C4 and #CFE1EE, then the word "Blotter" in Archivo 600 at 110% width, in paper white.
On posts the logo sits top left at 38 px, with the post's topic and slide counter top right.
On paper posts the logo stays on the night strip above the sheet, so it is always on night blue.

## Colour

| Role | Hex | Use |
|---|---|---|
| Night | `#061222` | Ground of every post |
| Surface | `#123249` | Cards, ledger rules, screenshot plates, a lighter post ground |
| Steel | `#2D5B75` | Frames and dividers |
| Steel light | `#447794` | Buttons, first logo candle, large accents |
| Candle 2 | `#7FA9C4` | Labels, second logo candle, the second line of a headline |
| Candle 3 | `#CFE1EE` | Third logo candle, paper rules |
| Paper | `#EEF3F7` | Text on night, the sheet of paper posts |
| TP | `#43D896` | Take profit only |
| SL | `#FF7377` | Stop loss only |
| BE | `#A9B8C6` | Break even only |

Text colours on night: headline #EEF3F7 (16.8:1), body #B4C7D5 (10.8:1), notes #8FAEC3 (8.1:1), labels #7FA9C4 (7.5:1).
On paper: ink #061222, secondary #2D5B75 (6.6:1). Never set small text in #447794 on night (3.9:1): it is for large type and shapes only.
The outcome colours match the journal's own Deep sea theme, so posts and app agree.

## Type

| Style | Face | Size on 1080 px | Notes |
|---|---|---|---|
| Display | Archivo 500, 110% width | 104 to 132 px, line height 0.96 to 1 | Tracking −0.02 em, sentence case |
| Headline | Archivo 500, 110% width | 68 to 84 px | |
| Small headline | Archivo 500 to 600 | 36 to 56 px | Card titles, figures |
| Lead | IBM Plex Sans 400 | 38 px, line height 1.42 | Max. three lines |
| Body | IBM Plex Sans 400 | 28 to 32 px | |
| Label | IBM Plex Sans 500 | 26 px, #7FA9C4 | Sentence case, no tracking |
| Note | IBM Plex Sans 400 | 24 px, #8FAEC3 | "Sample data", "Hypothetical example" |

Figures use tabular numbers. Nothing on a post is smaller than 24 px (about 9 pt on a phone).
Both faces are the journal's self-hosted files in `public/fonts`.

## Layout

- Canvas 1080 × 1440 px (3:4). Carousels use the same size on every slide.
- Margins 88 px left and right. Top bar at 76 px. Headline starts at 220 px. Footer line 64 px from the bottom.
- Two-column slides: text 88 to 488 px, screen from 520 or 560 px.
- One idea per slide. A headline, at most one lead paragraph, one visual.

## Components

- **Ledger rule.** 2 px lines in surface blue, like the pad's ruling. Used sparingly (post 01) and as dividers.
- **Paper sheet.** #EEF3F7 with #CFE1EE rules every 72 px and a #7FA9C4 margin line, 56 px inset from the edges, on a solid surface-blue plate offset 18 px. For educational and reflective posts.
- **Screenshot frame.** 2 px steel border, 24 px radius, and a solid surface plate offset 22 px instead of a drop shadow. Desktop crops may bleed off the right edge, phones sit in a flat surface-blue bezel.
- **Outcome squares and chips.** Solid squares or chips in TP, BE, SL colours with night-blue text. They are the only coloured elements.
- **Demo tag.** Bordered tag "Demo accounts for backtesting · No real money" on every prop-account slide.
- **Swipe.** "Swipe →" in label blue on carousel covers.

## Product screens

- Only the real journal. Screens are captured from this repository with sample data (`source/capture/`), never mocked or redrawn.
- Never distort a screen. Crop instead, tight enough that the interface stays readable on a phone.
- Every screen with numbers carries a note: "Sample data in the journal", "Sample session, illustrative data" or "Demo accounts for backtesting".
- Recapture when the interface changes, then rebuild.

## Voice

Calm, concise, slightly technical. We explain, we don't hype.

- Sentence case everywhere. Short sentences. Numbers as figures.
- Say what the product does, not what it will do for someone's life.
- No urgency, no exclamation marks, no emojis, no "secret", no "profitable".
- Captions in English, three to five hashtags at the end.

## Content rules

- No other companies' brand names: no trading platforms, charting tools, prop firms or data vendors.
- Prop accounts are always demo accounts for backtesting, with no real money, and are labelled as such.
- Setup names stay neutral: Breakout, Trend Pullback, Retest.
- No invented results, testimonials, reviews or user numbers. Examples are marked "Hypothetical example", app screens "Sample data".
- Only features that exist in the journal. Prices and plans as in `lib/plans.js`.

## Feed

Plan the grid newest first, as Instagram shows it. Alternate dark type posts, product posts, paper posts and data posts
so no two of the same kind sit side by side, and let paper posts run diagonally. Check the grid in `feed-preview/` before publishing.
