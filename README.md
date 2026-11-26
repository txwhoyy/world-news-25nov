# THE WORLD IN ONE PAGE — 32 stories, tariff lead: Wednesday 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/txwhoyy/world-news-25nov/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/txwhoyy/world-news-25nov/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A newspaper front page that sums up the world news of **Wednesday 25 November 2026** in a
single 1024×1024 PNG: **32 verified stories** across every region and field, led by the
Section 301 tariff plan, with a drawn bar chart of the proposed rates and a "Why it matters"
footer. Entering on [make.fun](https://make.fun) — play along with referral code `g586rfkm`.

## The page

"The World in One Page" — masthead with the date, one lead story with a drawn chart,
and 31 more stories in a dense three-column broadsheet grid, each with a headline, a
one-line summary, a region tag and its source. Every element is drawn from code with
Python and PIL; there are no photographs and no downloaded assets.

## The 32 stories

All 32 were verified against reporting published on 25 November 2026.

**Lead — Trade.** Trump proposes new tariffs on 14 nations: China faces 20% and the EU
and Japan 15% under Section 301 findings on excess factory capacity, rebuilding the
tariffs the Supreme Court struck down in February. Sources: Reuters · USTR.

**Trade & economy**
1. US growth revised up to 4.3% — third-quarter GDP is the fastest in three years.
   Source: Commerce Dept.
2. UK energy bills to jump 26% — Ofgem lifts the price cap to £2,166 a year from January.
   Source: Ofgem.
3. Tech rout sweeps Asia — Kospi plunges 6.2%, Nikkei 2.8%, Nasdaq falls 3%.
   Source: markets.
4. Dell lifts forecast on AI boom — AI server backlog hits a record $132.3bn.
   Source: Dell.
5. Bangladesh raises garment pay 36% — minimum wage rises to $139 a month after protests.
   Source: Reuters.

**Gulf & Middle East**
6. Houthi drones hit Riyadh tower — 11 hurt as drones strike the capital's tallest tower.
   Source: Saudi coalition.
7. US tells citizens: leave Iran now — hostilities could "escalate rapidly".
   Source: US State Dept.
8. Houthis threaten Red Sea ports. Source: Houthi statement.
9. Iran claims mines hit four tankers in Hormuz — unconfirmed by any maritime authority.
   Source: Iran claim.
10. Brent crude at $93.60. Source: markets.

**War in Ukraine**
11. Missiles hit a Kyiv shopping mall late Wednesday — seven wounded. Source: Kyiv mayor.
12. Poland plans a border no-fly zone by late December. Source: Warsaw.
13. Ukraine laser downs a jet drone — the Blysk laser's first kill. Source: Kyiv.
14. Drones set two Russian refineries ablaze in Samara. Source: Kyiv.
15. Russia lost nearly 500,000 troops, leaked data analysed by the BBC shows. Source: BBC.
16. Kyiv waits on the US for a peace-talks date. Source: Kyiv.
17. Drone kills two near Kyiv; another crashes at the Dutch embassy. Source: Kyiv.
18. Patriot missiles await a signature — 48 paid-for interceptors unapproved. Source: Kyiv.
19. Shops may stay open during yellow drone alerts until June 2027. Source: Kyiv.
20. Russian oil refining at a 20-year low after drone strikes. Source: Kyiv.

**Space & science**
21. First Pakistani reaches Tiangong — Muhammad Zeeshan Ali docks aboard Shenzhou-24.
    Source: China.
22. Beaver Supermoon, the largest of 2026, lights the skies. Source: astronomy.

**Disaster, diplomacy & courts**
23. Cairo tanker fire kills 31 on the Ring Road. Source: Egypt Health Ministry.
24. Solomons sign a $490m security pact with Australia. Source: Canberra.
25. Judges urge an end to the Netanyahu bribery case. Source: Jerusalem court.
26. A Ukraine–Russia prisoner swap is being prepared. Source: Kyiv.

**USA & life**
27. Macy's 100th Thanksgiving parade postponed to Saturday by a nor'easter.
    Source: NYC · Macy's.
28. Thanksgiving travel snarled — ground stops at Chicago O'Hare. Source: FAA.

**Sport**
29. Lille stun Bayern 2–1; Liverpool win 3–0 in the Champions League. Source: UEFA.
30. Gordon's double sinks Sabah 4–1 for Barcelona. Source: UEFA.
31. s1mple out at the PGL Singapore Major; FlyQuest and NiP advance. Source: PGL.

## Why it matters

One day, three shocks to the world order: America rewrites its tariff wall against 14
partners, the Gulf and Ukraine wars escalate in the same hours, and a Pakistani astronaut
joins China's station while markets slide.

## How the image is made

`render.py` draws `entry.png` (1024×1024, under 1 MiB) with Python and PIL from the
story list in the file — fixed fonts, fixed layout, no network, no randomness, no
timestamps, so every run writes byte-identical output (verified: repeated runs give
the same checksum). `main.ts` (Node 22, stdlib only) validates the committed
`entry.png` — PNG signature, IHDR size, IEND trailer, 1 MiB cap — and copies it to
the output directory.

```sh
python3 render.py            # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
