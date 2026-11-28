#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261127:
one 1024x1024 newspaper page summing up the world news of Friday 27 November 2026.
Layout follows the lane's NEWS MOTIF: hottest story biggest on top, size tiers by
importance, 10 illustrated panels + an ALSO ON index = 48 stories of the day.
All artwork is drawn here with PIL (flat shapes, no text inside pictures)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BG = (250, 246, 236)
INK = (18, 18, 18)
GREY = (90, 88, 80)
RED = (178, 30, 30)
PAPER_LINE = (40, 40, 40)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, text, font, maxw, lh, fill=INK, max_lines=None):
    lines = wrap(text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def centered(y, text, font, fill=INK):
    tw = d.textlength(text, font=font)
    d.text(((W - tw) / 2, y), text, font=font, fill=fill)

# ---------------------------------------------------------------- masthead
d.line([(14, 12), (1010, 12)], fill=PAPER_LINE, width=3)
d.line([(14, 18), (1010, 18)], fill=PAPER_LINE, width=1)
f_paper = F(SERIF_B, 23)
centered(24, "THE WORLD IN ONE IMAGE", f_paper)
d.text((14, 28), "ONE DAY", font=F(SANS_B, 12), fill=GREY)
r = "48 STORIES"
d.text((1010 - d.textlength(r, font=F(SANS_B, 12)), 28), r, font=F(SANS_B, 12), fill=GREY)
centered(52, "FRIDAY, 27 NOVEMBER 2026", F(SERIF_B, 51))
centered(110, "Every story on this page happened, or was first reported, on Friday 27 November 2026 — the whole day, in one picture.", F(SERIF_I, 15), fill=(60, 58, 52))
d.rectangle([14, 132, 1010, 136], fill=PAPER_LINE)

# ---------------------------------------------------------------- artwork helpers
def art_hero(x, y, w, h):
    for i in range(6):  # dusk bands
        c = [(58, 48, 74), (96, 56, 84), (140, 66, 82), (184, 92, 74), (214, 128, 74), (232, 168, 92)][i]
        d.rectangle([x, y + h * i // 6, x + w, y + h * (i + 1) // 6], fill=c)
    base = y + h - 26
    for bx, bw, bh in [(0, 46, 34), (52, 34, 48), (92, 54, 28), (152, 38, 42), (196, 58, 32), (260, 40, 46), (306, 52, 30), (362, 32, 40)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(24, 20, 30))
    d.rectangle([x, base, x + w, y + h], fill=(16, 14, 20))
    cx, cy = x + w - 108, y + 34  # drone
    d.ellipse([cx - 26, cy - 6, cx + 26, cy + 6], fill=(20, 20, 24))
    for dx in (-34, 34):
        d.line([(cx + dx - 12, cy - 12), (cx + dx + 12, cy - 12)], fill=(20, 20, 24), width=3)
        d.line([(cx, cy), (cx + dx, cy - 10)], fill=(20, 20, 24), width=3)
    ex, ey = x + 66, y + h - 58  # explosion burst
    for a in range(0, 360, 30):
        import math
        d.line([(ex, ey), (ex + 26 * math.cos(math.radians(a)), ey + 26 * math.sin(math.radians(a)))], fill=(255, 176, 66), width=4)
    d.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=(255, 120, 40))

def art_ship(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(126, 178, 204))
    d.ellipse([x + w - 42, y + 8, x + w - 14, y + 36], fill=(250, 214, 90))
    sea = y + h - 30
    d.rectangle([x, sea, x + w, y + h], fill=(38, 92, 140))
    hx, hy = x + 16, sea - 16
    d.polygon([(hx, hy), (hx + w - 60, hy), (hx + w - 78, hy + 14), (hx + 12, hy + 14)], fill=(52, 54, 60))
    for i, c in enumerate([(178, 30, 30), (30, 110, 60), (30, 70, 160), (220, 150, 30)]):
        d.rectangle([hx + 14 + i * 26, hy - 14, hx + 36 + i * 26, hy - 2], fill=c)
    d.rectangle([hx + w - 96, hy - 26, hx + w - 82, hy - 2], fill=(230, 230, 225))
    for i in range(5):
        d.arc([x + 8 + i * 24, sea + 4, x + 32 + i * 24, sea + 16], 180, 360, fill=(210, 232, 245), width=2)

def art_ukraine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h // 2], fill=(38, 92, 172))
    d.rectangle([x, y + h // 2, x + w, y + h], fill=(244, 200, 40))
    import math
    pts = [(x + 8 + t * (w - 40) / 20, y + h - 14 - 44 * math.sin(math.pi * t / 20)) for t in range(21)]
    d.line(pts, fill=(255, 255, 255), width=3)
    d.polygon([(x + w - 30, y + 16), (x + w - 16, y + 26), (x + w - 32, y + 30)], fill=(240, 240, 240))
    for bx, bw, bh in [(6, 20, 16), (30, 14, 24), (48, 22, 13)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(30, 30, 34))

def art_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 78, 96))
    d.ellipse([x + 14, y + 8, x + 86, y + 40], fill=(44, 48, 60))
    d.ellipse([x + 54, y + 4, x + 138, y + 44], fill=(52, 57, 70))
    d.polygon([(x + 74, y + 38), (x + 58, y + 66), (x + 72, y + 64), (x + 62, y + 92), (x + 88, y + 56), (x + 76, y + 58), (x + 90, y + 38)], fill=(255, 205, 50))
    for rx in range(x + 8, x + w - 6, 17):
        d.line([(rx, y + h - 26), (rx - 4, y + h - 12)], fill=(170, 200, 230), width=2)
    d.rectangle([x + w - 44, y + h - 30, x + w - 14, y + h - 8], fill=(30, 30, 36))
    d.polygon([(x + w - 48, y + h - 30), (x + w - 29, y + h - 44), (x + w - 10, y + h - 30)], fill=(20, 20, 24))

def art_ballot(x, y, w, h, cols):
    d.rectangle([x, y, x + w, y + h], fill=cols[0])
    bw, bh = 58, max(14, h - 16)
    bx, by = x + w // 2 - bw // 2, y + h - bh - 2
    d.rectangle([bx + 10, by - 9, bx + bw - 10, by + 1], fill=(250, 250, 248))
    d.line([(bx + 17, by - 7), (bx + 23, by - 2), (bx + 38, by - 8)], fill=cols[1], width=2)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(90, 90, 96))
    d.rectangle([bx + 6, by + 3, bx + bw - 6, by + 6], fill=(40, 40, 44))

def art_school(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 224))
    d.rectangle([x + 16, y + h - 42, x + 76, y + h - 6], fill=(214, 188, 150))
    d.polygon([(x + 10, y + h - 42), (x + 46, y + h - 58), (x + 82, y + h - 42)], fill=(150, 60, 44))
    d.rectangle([x + 40, y + h - 26, x + 52, y + h - 6], fill=(90, 62, 40))
    d.line([(x + 96, y + 14), (x + 96, y + h - 8)], fill=(60, 60, 60), width=2)
    d.polygon([(x + 96, y + 14), (x + 116, y + 19), (x + 96, y + 25)], fill=(30, 130, 76))

def art_medic(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 198, 184))
    d.rectangle([x + 12, y + 14, x + 56, y + h - 10], fill=(236, 236, 232))
    d.rectangle([x + 26, y + 22, x + 42, y + 38], fill=(200, 40, 40))
    d.rectangle([x + 30, y + 18, x + 38, y + 42], fill=(200, 40, 40))
    d.rectangle([x + 64, y + h - 30, x + w - 10, y + h - 10], fill=(240, 240, 238))
    d.rectangle([x + 78, y + h - 44, x + w - 24, y + h - 30], fill=(240, 240, 238))
    d.ellipse([x + 74, y + h - 14, x + 86, y + h - 2], fill=(30, 30, 30))
    d.ellipse([x + w - 34, y + h - 14, x + w - 22, y + h - 2], fill=(30, 30, 30))

def art_desert(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 205, 140))
    d.ellipse([x + w - 36, y + 5, x + w - 12, y + 29], fill=(250, 170, 50))
    d.polygon([(x, y + h), (x + w // 2, y + h - 20), (x + w, y + h)], fill=(214, 168, 96))
    d.polygon([(x + 14, y + 12), (x + 34, y + 12), (x + 34, y + 30), (x + 24, y + 38), (x + 14, y + 30)], fill=(120, 84, 40))
    d.rectangle([x + 21, y + 17, x + 27, y + 23], fill=(240, 230, 200))

def art_chart(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 34, 26))
    for i, bh in enumerate([10, 16, 13, 22, 28]):
        d.rectangle([x + 10 + i * 22, y + h - 8 - bh, x + 26 + i * 22, y + h - 8], fill=(46, 160, 90))
    pts = [(x + 10, y + h - 20), (x + 36, y + h - 30), (x + 62, y + h - 26), (x + 88, y + h - 42), (x + 114, y + h - 52)]
    d.line(pts, fill=(120, 255, 160), width=3)
    d.polygon([(x + 114, y + h - 52), (x + 104, y + h - 50), (x + 112, y + h - 42)], fill=(120, 255, 160))

def art_flag_es(x, y, w, h):
    d.rectangle([x, y, x + w, y + h // 4], fill=(196, 40, 44))
    d.rectangle([x, y + h // 4, x + w, y + 3 * h // 4], fill=(244, 196, 48))
    d.rectangle([x, y + 3 * h // 4, x + w, y + h], fill=(196, 40, 44))
    d.rectangle([x + 12, y + h // 2 - 7, x + 26, y + h // 2 + 7], fill=(150, 30, 60))

ART = {"hero": art_hero, "ship": art_ship, "ukraine": art_ukraine, "storm": art_storm,
       "nz": lambda x, y, w, h: art_ballot(x, y, w, h, [(36, 60, 120), (200, 40, 40)]),
       "school": art_school, "medic": art_medic, "desert": art_desert,
       "chart": art_chart, "spain": art_flag_es}

def paste_art(name, x, y, w, h):
    sub = Image.new("RGB", (w, h), BG)
    sd = ImageDraw.Draw(sub)
    old = globals()["d"]
    globals()["d"] = sd
    try:
        ART[name](0, 0, w, h)
    finally:
        globals()["d"] = old
    img.paste(sub, (x, y))

def panel(x, y, w, h, art, kicker, kcolor, headline, hf_size, summary=None, sf_size=12.5, art_h=38):
    d.rectangle([x, y, x + w, y + h], outline=PAPER_LINE, width=1)
    paste_art(art, x + 7, y + 7, w - 14, art_h)
    ky = y + art_h + 12
    d.text((x + 9, ky), kicker, font=F(SANS_B, 10), fill=kcolor)
    text_block(x + 9, ky + 14, headline, F(SERIF_B, hf_size), w - 18, int(hf_size * 1.22))
    if summary:
        text_block(x + 9, y + h - 30, summary, F(SANS, sf_size), w - 18, int(sf_size * 1.3), fill=(50, 48, 44), max_lines=2)

# ---------------------------------------------------------------- hero
HX, HY, HW, HH = 14, 142, 996, 258
d.rectangle([HX, HY, HX + HW, HY + HH], outline=PAPER_LINE, width=2)
_kick = "★ TOP STORY — THE IRAN WAR"
_kw = d.textlength(_kick, font=F(SANS_B, 15))
d.rectangle([HX + 12, HY + 10, HX + 24 + _kw, HY + 36], fill=RED)
d.text((HX + 22, HY + 15), _kick, font=F(SANS_B, 15), fill=(255, 255, 255))
text_block(HX + 12, HY + 44, "DRONE ATTACK KILLS TWO ITALIANS IN KUWAIT; ITALY BLAMES IRAN, TEHRAN DENIES",
           F(SERIF_B, 34), HW - 24, 41, max_lines=2)
paste_art("hero", HX + 12, HY + 132, 400, 108)
text_block(HX + 428, HY + 136,
           "A drone strike in Kuwait killed two Italian technicians on Friday, the Iran war's deadliest day yet for Europe. "
           "Rome and Kuwait City blamed Tehran; Iran denied any role and proposed a joint fact-finding mission. "
           "Washington said victory in the war is near as its navy tightened the blockade of Iranian ports.",
           F(SANS, 16), HW - 440, 21)

# ---------------------------------------------------------------- tier 2
def panel2(x, y, art, kicker, kcolor, headline, summary):
    w, h = 488, 136
    d.rectangle([x, y, x + w, y + h], outline=PAPER_LINE, width=1)
    paste_art(art, x + 9, y + 9, 118, 118)
    d.text((x + 138, y + 10), kicker, font=F(SANS_B, 10), fill=kcolor)
    text_block(x + 138, y + 25, headline, F(SERIF_B, 19), w - 148, 23, max_lines=3)
    text_block(x + 138, y + 92, summary, F(SANS, 12), w - 148, 14.5, fill=(50, 48, 44), max_lines=3)

panel2(14, 408, "ship", "MIDDLE EAST — GULF OF OMAN", (30, 80, 140),
       "US NAVY DISABLES SHIP BREACHING IRAN BLOCKADE",
       "US forces stopped a merchant ship in the Gulf of Oman that tried to run the blockade of Iranian ports.")
panel2(522, 408, "ukraine", "EUROPE — UKRAINE WAR", (38, 92, 172),
       "ZELENSKYY WARNS OF NEW RUSSIAN MASS STRIKE",
       "Kyiv urges Washington to pressure Putin after overnight strikes wound seven in the capital; Ukraine also offers a Black Sea ceasefire.")

# ---------------------------------------------------------------- tier 3
panel(14, 552, 325, 132, "storm", "AMERICAS — WEATHER", (70, 78, 96),
      "THANKSGIVING STORMS CUT POWER TO NEARLY A MILLION US HOMES; MACY'S PARADE POSTPONED", 14.5, art_h=34)
panel(349, 552, 325, 132, "nz", "OCEANIA — ELECTION", (36, 60, 120),
      "NEW ZEALAND COALITION FALLS ONE SEAT SHORT — 65 OF 130; CENTRIST PARTY DECIDES", 14.5, art_h=34)
panel(684, 552, 326, 132, "school", "ASIA — AFGHANISTAN", (150, 60, 44),
      "BLAST AT AFGHAN SCHOOL KILLS 7 STUDENTS, WOUNDS MORE THAN 90 IN KUNAR", 14.5, art_h=34)

# ---------------------------------------------------------------- tier 4
panel(14, 692, 240, 104, "medic", "MIDDLE EAST — GAZA", (178, 30, 30),
      "GAZA: ISRAELI STRIKE KILLS TWO DOCTORS WITHOUT BORDERS MEDICS", 13, art_h=26)
panel(264, 692, 240, 104, "desert", "AFRICA — NIGER", (150, 100, 30),
      "NIGER: 13 SOLDIERS KILLED IN ATTACK NEAR MALI BORDER", 13, art_h=26)
panel(514, 692, 240, 104, "chart", "MARKETS — WALL STREET", (30, 110, 60),
      "S&P 500 JUMPS 1.6% — WALL STREET'S BEST WEEK IN OVER A YEAR", 13, art_h=26)
panel(764, 692, 246, 104, "spain", "EUROPE — SPAIN", (178, 30, 30),
      "SPAIN: SÁNCHEZ MAKES FINAL PITCH IN TIGHT ELECTION RACE", 13, art_h=26)

# ---------------------------------------------------------------- ALSO ON
AY = 804
d.rectangle([14, AY, 1010, AY + 24], fill=INK)
d.text((22, AY + 5), "ALSO ON FRIDAY 27 NOVEMBER — 38 MORE STORIES", font=F(SANS_B, 14), fill=(255, 255, 255))
src = "AP · REUTERS · BBC · AL JAZEERA · FRANCE 24"
d.text((1010 - 8 - d.textlength(src, font=F(SANS, 10)), AY + 7), src, font=F(SANS, 10), fill=(210, 208, 200))

ALSO = [
    "EU budget summit deadlocks; deal put off to December",
    "Macron: big EU budget cuts a 'strategic mistake'",
    "West Bank: Israel razes 50 structures in Samra village",
    "Lebanon PM: plan to keep UN peacekeepers past mandate",
    "Pakistan, Turkey vow to back Saudi Arabia vs Houthis",
    "Black Friday: essentials fill carts, AI steers deals",
    "Argentina bars central bank printing money for state",
    "Canada top court upholds Quebec religious-symbols ban",
    "Los Angeles schools block Google AI on student devices",
    "OpenAI countersues Apple over trade secrets (FT)",
    "Kenya cult leader guilty over 100+ starvation deaths",
    "Mexico protests DEA tip line on Sinaloa corruption",
    "Netanyahu: my corruption trial is 'falling apart'",
    "S&P lifts Hungary outlook on budget and euro aims",
    "Hundreds of migrants reach Spain's Canary Islands",
    "Taiwan counts local-election votes as China watches",
    "Hasina, sentenced to death, vows Dec 16 return home",
    "AFP takes content platform offline after cyberattack",
    "ICJ ruling: what next for 1M+ Rohingya survivors?",
    "Belgium opens Europe's biggest satellite factory",
    "Poland signs $300M AI defence deal with Palantir",
    "FCC: SpaceX may plan 1M satellites for AI in orbit",
    "Xpeng: humanoid robot could do chores in 1-2 years",
    "Extreme El Nino drives historic California ocean surges",
    "Ukraine says laser weapon downed a Russian drone",
    "Ukraine strikes cut Russian refining to 20-year low",
    "Seoul nominee vows 'realistic' line on North Korea",
    "Syria seizes 783,000 Captagon pills from Lebanon",
    "Huge blast at Bangkok oil depot lights up the sky",
    "Rescuers hunt 13 trapped in illegal mine; 13 dead",
    "Pakistan building collapse: toll 8, about 10 missing",
    "Albania: clashes as crowds demand PM Rama resign",
    "Puerto Rico: thousands join 'Day of National Outrage'",
    "Serbia students pick professor as president candidate",
    "Bayeux Tapestry slightly damaged in museum move",
    "Australian wrestler Bronson Reed dies aged 38",
    "NFL Thanksgiving tripleheader: comebacks galore",
    "Princess of Wales opens up on cancer in new film",
]
assert len(ALSO) == 38, len(ALSO)
cols_x = [14, 346, 678]
cols_w = [322, 322, 332]
f_also = F(SANS, 11)
for i, item in enumerate(ALSO):
    col, row = divmod(i, 13)
    x, y = cols_x[col] + 2, AY + 32 + row * 13.4
    t = "▪ " + item
    fnt = f_also
    if d.textlength(t, font=fnt) > cols_w[col] - 4:
        fnt = F(SANS, 10)
    d.text((x, y), t, font=fnt, fill=(35, 33, 30))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes; stories =", 10 + len(ALSO))
