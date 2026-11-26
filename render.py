#!/usr/bin/env python3
"""Render 'The World in One Page' — a 1024x1024 newspaper front page summing
up Wednesday 25 November 2026. Deterministic: fixed fonts, fixed layout, no
network, no randomness, no timestamps. Run: python3 render.py -> entry.png

32 stories, all verified against reporting published on 25 November 2026:
the Section 301 tariff lead, markets, the Gulf, the war in Ukraine, space,
a Cairo disaster, courts, Thanksgiving in the US, and sport.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (251, 247, 238)
INK = (20, 20, 20)
RED = (163, 30, 34)
MUTED = (98, 92, 82)
RULE = (70, 66, 58)
HAIR = (190, 184, 170)
BLUE = (38, 68, 110)
TEAL = (24, 110, 110)
GOLD = (146, 104, 16)
GREEN = (46, 110, 60)
PURPLE = (96, 60, 120)
DARKRED = (120, 40, 40)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

TAG_COLORS = {
    "TRADE": RED,
    "GULF": GOLD,
    "WAR": DARKRED,
    "SPACE": BLUE,
    "WORLD": TEAL,
    "USA": GREEN,
    "SPORT": PURPLE,
}

LEAD = {
    "kicker": "LEAD  ·  TRADE WAR RETURNS",
    "headline": "Trump proposes new tariffs on 14 nations",
    "summary": (
        "China faces 20%, the EU and Japan 15%, under Section 301 findings on "
        "excess capacity. Hearings open 25 January 2027."
    ),
    "source": "Reuters  \u00b7  USTR",
}
# Proposed tariff rates, percent on goods (USTR, 25 Nov 2026).
TARIFFS = [("Vietnam", 35), ("China", 20), ("Singapore", 20),
           ("India", 17), ("EU \u00b7 Japan", 15)]

# (tag, headline, one-line summary, source) — 31 stories.
STORIES = [
    ("TRADE", "US growth revised up to 4.3%",
     "Third-quarter GDP is the fastest in three years, powered by consumers and AI investment.",
     "Commerce Dept"),
    ("TRADE", "UK energy bills to jump 26%",
     "Ofgem lifts the price cap to \u00a32,166 a year from January, blaming gas prices and the Iran war.",
     "Ofgem"),
    ("TRADE", "Tech rout sweeps Asia",
     "Kospi plunges 6.2% and Nikkei 2.8% as chip stocks collapse; the Nasdaq falls 3%.",
     "Markets"),
    ("TRADE", "Dell lifts forecast on AI boom",
     "Its AI server backlog hits a record $132.3bn as quarterly revenue doubles to $54.9bn.",
     "Dell"),
    ("TRADE", "Bangladesh raises garment pay 36%",
     "The minimum wage rises to $139 a month after weeks of protests; workers say it is still too little.",
     "Reuters"),
    ("GULF", "Houthi drones hit Riyadh tower",
     "Eleven are hurt as drones strike the capital's tallest tower; the coalition hits Hodeidah port.",
     "Saudi coalition"),
    ("GULF", "US tells citizens: leave Iran now",
     "Washington warns hostilities could \u2018escalate rapidly\u2019 after the Riyadh tower strike.",
     "US State Dept"),
    ("GULF", "Houthis threaten Red Sea ports",
     "The group warns Saudi ports are targets as Yemen's army says it halted an advance on Aden.",
     "Houthi statement"),
    ("GULF", "Iran claims mines hit four tankers",
     "Tehran says mines set four tankers ablaze in Hormuz; no maritime authority confirms it.",
     "Iran claim"),
    ("GULF", "Brent crude at $93.60",
     "Oil climbs for a third straight day as Gulf attacks and Hormuz fears mount.",
     "Markets"),
    ("WAR", "Missiles hit Kyiv shopping mall",
     "Russian ballistic missiles strike a mall late on Wednesday; seven are wounded in the capital.",
     "Kyiv mayor"),
    ("WAR", "Poland plans border no-fly zone",
     "Warsaw will ban flights near Ukraine by late December and presses NATO to down missiles.",
     "Warsaw"),
    ("WAR", "Ukraine laser downs jet drone",
     "A combat laser named Blysk shoots down a Russian jet-powered Geran drone for the first time.",
     "Kyiv"),
    ("WAR", "Drones set two Russian refineries ablaze",
     "Ukrainian strikes hit refineries in the Samara region, some 800 km inside Russia.",
     "Kyiv"),
    ("WAR", "Russia lost nearly 500,000 troops",
     "Leaked Russian data analysed by the BBC puts the war dead far above official figures.",
     "BBC"),
    ("WAR", "Kyiv waits on US for talks date",
     "Zelenskyy says Ukraine is waiting for Washington to set the next round of peace talks.",
     "Kyiv"),
    ("WAR", "Drone kills two near Kyiv",
     "A Russian drone destroys a flat block in Dymer; another crashes at the Dutch embassy.",
     "Kyiv"),
    ("WAR", "Patriot missiles await a signature",
     "48 interceptors already paid for by allies sit unapproved in Washington.",
     "Kyiv"),
    ("SPACE", "First Pakistani reaches Tiangong",
     "Muhammad Zeeshan Ali docks aboard Shenzhou-24, the first foreigner on China's station.",
     "China"),
    ("SPACE", "Beaver Supermoon lights the skies",
     "The largest supermoon of 2026 rises over cities from Salzburg to Srinagar.",
     "Astronomy"),
    ("WORLD", "Cairo tanker fire kills 31",
     "A fuel tanker overturns on the Ring Road and bursts into flames; 21 more are injured.",
     "Egypt Health Min."),
    ("WORLD", "Solomons sign Australia pact",
     "A $490m security treaty names Canberra the islands' primary security partner.",
     "Canberra"),
    ("WORLD", "Judges urge end to Netanyahu case",
     "Jerusalem judges say the bribery charge has serious problems and press both sides to settle.",
     "Jerusalem court"),
    ("WORLD", "Prisoner swap being prepared",
     "Ukraine and Russia prepare a large-scale exchange of prisoners of war.",
     "Kyiv"),
    ("USA", "Macy's parade postponed",
     "The 100th Thanksgiving parade moves to Saturday as a nor'easter bears down on New York.",
     "NYC \u00b7 Macy's"),
    ("USA", "Thanksgiving travel snarled",
     "Ground stops hit Chicago O'Hare twice in two days as the holiday rush begins.",
     "FAA"),
    ("SPORT", "Lille stun Bayern 2\u20131",
     "Liverpool win 3\u20130 as the Champions League late games deliver upsets.",
     "UEFA"),
    ("SPORT", "Gordon double sinks Sabah 4\u20131",
     "Barcelona cruise in Baku and climb to fourth in the Champions League table.",
     "UEFA"),
    ("SPORT", "s1mple out at Singapore Major",
     "FlyQuest and NiP advance at the PGL Major as the star's run ends.",
     "PGL"),
    ("WAR", "Shops may stay open in alerts",
     "Ukraine lets businesses without shelters trade during yellow drone alerts until June 2027.",
     "Kyiv"),
    ("WAR", "Russian refining at 20-year low",
     "Ukrainian drone strikes push Russian oil refining to its lowest in two decades.",
     "Kyiv"),
]

WHY_IT_MATTERS = (
    "One day, three shocks: America rewrites its tariff wall against 14 partners, "
    "the Gulf and Ukraine wars escalate, and a Pakistani astronaut joins China's station."
)
SOURCES_LINE = (
    "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 USTR \u00b7 Ofgem \u00b7 Al Jazeera \u00b7 "
    "BusinessWorld \u00b7 Kyiv Independent \u00b7 Anadolu \u00b7 TBS News \u2014 all events "
    "of Wednesday 25 November 2026."
)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w, max_lines):
    """Greedy word wrap, at most max_lines; last line gets an ellipsis if cut."""
    words = text.split()
    lines, cur = [], ""
    idx = 0
    while idx < len(words):
        trial = (cur + " " + words[idx]).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
            idx += 1
        else:
            if cur:
                lines.append(cur)
                cur = ""
                if len(lines) == max_lines:
                    break
            else:
                # One word wider than the column: hard-cut it.
                cut = words[idx]
                while cut and draw.textlength(cut, font=fnt) > max_w:
                    cut = cut[:-1]
                lines.append(cut)
                idx += 1
                if len(lines) == max_lines:
                    break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if idx < len(words) and lines:
        last = lines[-1]
        while last and draw.textlength(last + "\u2026", font=fnt) > max_w:
            last = last[:-1].rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = (last + "\u2026") if last else "\u2026"
    return lines


def draw_globe(draw, cx, cy, r):
    """A simple wire globe: circle, meridians, parallels."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    for k in (0.45, 0.8):
        w = int(r * k)
        draw.ellipse([cx - w, cy - r, cx + w, cy + r], outline=INK, width=1)
    for dy in (-r // 2, 0, r // 2):
        half = int((r * r - dy * dy) ** 0.5)
        draw.line([cx - half, cy + dy, cx + half, cy + dy], fill=INK, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=INK, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- Masthead -------------------------------------------------------
    draw_globe(d, 64, 66, 30)
    title_f = font(SERIF_B, 44)
    d.text((W // 2, 44), "THE WORLD IN ONE PAGE", font=title_f,
           fill=INK, anchor="mt")
    date_f = font(SANS_B, 15)
    d.text((W // 2, 92),
           "WEDNESDAY, 25 NOVEMBER 2026  \u00b7  32 STORIES  \u00b7  "
           "EVERY REGION, EVERY FIELD",
           font=date_f, fill=RED, anchor="mt")
    d.line([28, 116, W - 28, 116], fill=INK, width=2)
    d.line([28, 120, W - 28, 120], fill=INK, width=1)

    # ---- Lead story -----------------------------------------------------
    lx, lw = 28, 622
    ly = 132
    kick_f = font(SANS_B, 12)
    d.text((lx, ly), LEAD["kicker"], font=kick_f, fill=RED)
    head_f = font(SERIF_B, 30)
    y = ly + 20
    for line in wrap(d, LEAD["headline"], head_f, lw, 2):
        d.text((lx, y), line, font=head_f, fill=INK)
        y += 36
    sum_f = font(SANS, 14)
    for line in wrap(d, LEAD["summary"], sum_f, lw, 3):
        d.text((lx, y), line, font=sum_f, fill=INK)
        y += 19
    src_f = font(SANS_B, 11)
    d.text((lx, y + 3), LEAD["source"], font=src_f, fill=MUTED)

    # ---- Tariff bar chart (lead art) ------------------------------------
    cx0, cw = 682, 314
    d.text((cx0, ly), "PROPOSED TARIFFS \u2014 % ON GOODS",
           font=kick_f, fill=INK)
    bar_y = ly + 24
    lab_f = font(SANS, 11)
    val_f = font(SANS_B, 11)
    max_bar = 180
    for name, pct in TARIFFS:
        d.text((cx0, bar_y), name, font=lab_f, fill=INK)
        bx = cx0 + 92
        bw = max(8, int(max_bar * pct / 35.0))
        d.rectangle([bx, bar_y + 1, bx + bw, bar_y + 13], fill=RED)
        d.text((bx + bw + 6, bar_y), f"{pct}%", font=val_f, fill=INK)
        bar_y += 22
    d.text((cx0, bar_y + 2), "USTR Section 301 plan, 25 Nov 2026",
           font=font(SANS, 10), fill=MUTED)
    d.line([28, 292, W - 28, 292], fill=INK, width=2)

    # ---- Story grid: 3 columns x 11 rows --------------------------------
    col_w, gap = 314, 13
    xs = [28, 28 + col_w + gap, 28 + 2 * (col_w + gap)]
    y0, row_h = 304, 59
    h_f = font(SANS_B, 13)
    s_f = font(SANS, 11)
    t_f = font(SANS_B, 10)
    for i, (tag, headline, summary, source) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = xs[col]
        y = y0 + row * row_h
        for line in wrap(d, headline, h_f, col_w, 2):
            d.text((x, y), line, font=h_f, fill=INK)
            y += 15
        s_lines = wrap(d, summary, s_f, col_w, 1)
        if s_lines:
            d.text((x, y), s_lines[0], font=s_f, fill=(60, 58, 52))
            y += 14
        d.text((x, y), tag + "  \u00b7  ", font=t_f, fill=TAG_COLORS[tag])
        tw = d.textlength(tag + "  \u00b7  ", font=t_f)
        d.text((x + tw, y), source, font=font(SANS, 10), fill=MUTED)
        if row < 10:
            d.line([x, y0 + (row + 1) * row_h - 6,
                    x + col_w, y0 + (row + 1) * row_h - 6],
                   fill=HAIR, width=1)
    for gx in (xs[1] - gap // 2 - 1, xs[2] - gap // 2 - 1):
        d.line([gx, y0, gx, y0 + 11 * row_h - 12], fill=HAIR, width=1)

    # ---- Footer: why it matters ------------------------------------------
    fy = 962
    d.line([28, fy - 8, W - 28, fy - 8], fill=INK, width=2)
    d.text((28, fy), "WHY IT MATTERS", font=font(SANS_B, 12), fill=RED)
    why_f = font(SANS, 12)
    wy = fy + 17
    for line in wrap(d, WHY_IT_MATTERS, why_f, W - 56, 2):
        d.text((28, wy), line, font=why_f, fill=INK)
        wy += 15
    d.text((28, wy + 2), SOURCES_LINE, font=font(SANS, 10), fill=MUTED)

    img.save("entry.png")
    print(f"wrote entry.png {W}x{H}")


if __name__ == "__main__":
    main()
