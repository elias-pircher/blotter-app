# Explainers · what Blotter does, what it gives you, why it's the better journal

Four carousels, 19 slides, 1080 × 1440, Night desk design. They answer the question every polarising post raises:
"OK, so what is this thing?" Every claim comes from the landing page and the journal in this repository; screens are sample data.

| Post | Slides | What it does |
|---|---|---|
| E1 · Everything you can do in Blotter | 6 | Feature tour: journal, outlooks and learnings, backtesting, demo prop accounts, the rest. Every slide pairs "What it does" with "What you get". |
| E2 · Blotter vs. the usual setup | 3 | The DIY stack (spreadsheet, screenshot folder, notes app) against Blotter, task by task. Names no other product. |
| E3 · 5 reasons Blotter is the better journal | 6 | Measures what you control · one app instead of four · fast enough for every day · private by default · fair and flexible. Paper style. |
| E4 · Which plan is right for you? | 4 | Journal, Journal + Backtesting, Pro: who each is for and what's included. |

## When to post, and pin

People who find Blotter through the campaign land on the profile and need the explanation first. So:

| Date | Post | Note |
|---|---|---|
| Mon 7 Dec | E1 | Launch day, in the evening after the manifesto. **Pin it.** |
| Sat 12 Dec | E2 | |
| Sun 13 Dec | E3 | **Pin it.** |
| Sat 19 Dec | E4 | **Pin it.** The three pinned posts stay at the top of the profile: what it does, why it's better, which plan. |

## Captions

### E1 · Everything you can do in Blotter
Everything Blotter does, and what each part does for you.

Journal: TP, BE or SL in one tap, the chart with ⌘V, a calendar with win rate and weekly summary.
Outlooks and learnings: the plan before the session, the lesson after it.
Backtesting: replay the market candle by candle, every trade in R.
Demo prop accounts: practise profit target, daily loss and max loss, without real money.

Save it for later. 3 days free, then from €7.99 a month. Screens show sample data.

#tradingjournal #backtesting #tradingtools #daytrading

### E2 · Blotter vs. the usual setup
A spreadsheet, a screenshot folder and a notes app can almost be a trading journal. Almost.

Same discipline, less admin: paste the chart, tap the outcome, and the calendar, win rate and weekly summary fill themselves in.

#tradingjournal #tradereview #tradingtools #tradingdiscipline

### E3 · 5 reasons Blotter is the better journal
1. It measures what you control: TP, BE or SL, not your balance.
2. One app instead of four: journal, backtesting, demo prop accounts.
3. Fast enough for every day: one tap, ⌘V, done.
4. Private by default: your own data area, screenshots stored privately.
5. Fair and flexible: from €7.99, 3 days free, cancel monthly.

Which one matters most to you?

#tradingjournal #tradingdiscipline #daytrading #tradingpsychology

### E4 · Which plan is right for you?
Journal if you trade live and want to see your discipline. Journal + Backtesting if you want to test a setup first. Pro if you trade a prop challenge and want to practise its rules on demo accounts.

Every plan starts with 3 days free. Cancel monthly, switch any time.

#tradingjournal #backtesting #propfirm #futurestrading

## Rebuild

```bash
cd marketing/instagram/explainers/source
python3 build.py          # all four; or: python3 build.py e1 e3
```

Copy and layout live in `source/explainers.py`; it uses the brand files in `../source/`.
