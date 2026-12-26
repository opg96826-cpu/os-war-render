"""Build shots.json for 'The Operating System War: Bill Gates vs. Steve Jobs' (Vintage 2K).
Enforces:
- 0.00 to 906.00s timeline (voiceover ends at 900.98s, audio 902.33s, endcard holds to 906.0s)
- 55 crisp unique archival images used (skipping low-res 229x288 paul_allen)
- Zero hero repeats (only opening desk prints/target reappear later as full shots)
- Strictly landscape/square images (w >= h) for living and year shots
- Zero consecutive same shot type (except desk -> living)
- Plain ASCII only in Quicksand postcard text (no Unicode arrows)
"""
import json, os
from PIL import Image

PROJ = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(PROJ, "img")
DURATION = 906.0

def dim(name):
    with Image.open(os.path.join(IMG_DIR, f"{name}.jpg")) as im:
        return im.size

def desk(start, prints, target, year_text, year_at, sub):
    return {
        "type": "desk",
        "start": start,
        "prints": prints,
        "target": target,
        "year": {"text": year_text, "at": year_at},
        "sub": sub,
    }

def living(start, image, label, label_at=None, tin="cut", zoom=1.08, pan=30, dark=0.08, smoke=None):
    s = {
        "type": "living",
        "start": start,
        "in": tin,
        "image": image,
        "label": label,
        "label_at": label_at if label_at is not None else round(start + 0.45, 2),
        "zoom": zoom,
        "pan": pan,
        "dark": dark,
    }
    if smoke:
        s["smoke"] = smoke
    return s

def postcard(start, layout, photos, lines, tin="blurwash", foot=None):
    return {
        "type": "postcard",
        "start": start,
        "in": tin,
        "layout": layout,
        "photos": [{"img": p[0], "label": p[1]} for p in photos],
        "lines": [{"text": ln[0], "at": ln[1]} for ln in lines],
        **({"foot": foot} if foot else {}),
    }

def year_shot(start, image, year_text, year_at, side, info, tin="cut", foot=None):
    return {
        "type": "year",
        "start": start,
        "in": tin,
        "image": image,
        "year": {
            "text": year_text,
            "at": year_at,
            "side": side,
            "info": info,
        },
        **({"foot": foot} if foot else {}),
    }

def plates(start, imgs, card_head, card_lines, tin="bfly", card_at=None):
    return {
        "type": "plates",
        "start": start,
        "in": tin,
        "plates": [{"img": im, "ring_at": round(start + 0.9 + idx * 0.6, 2)} for idx, im in enumerate(imgs)],
        "card": {
            "head": card_head,
            "at": card_at if card_at is not None else round(start + 0.4, 2),
            "lines": card_lines,
        },
    }

def title(start, main, sub, tin="bfly", at=None, sub_at=None):
    return {
        "type": "title",
        "start": start,
        "in": tin,
        "title": main,
        "sub": sub,
        "at": at if at is not None else round(start + 0.15, 2),
        "sub_at": sub_at if sub_at is not None else round(start + 1.25, 2),
    }

def endcard(start, main, sub):
    return {
        "type": "endcard",
        "start": start,
        "in": "tvoff",
        "title": main,
        "sub": sub,
    }

# Exact word-aligned shot timeline covering all 6 acts + Epilogue
shots = [
    # --- COLD OPEN: AUGUST 1997, MACWORLD BOSTON (0.00 - 64.72) ---
    desk(
        0.00,
        ["apple_garage", "altair_8800", "macintosh_128k", "xerox_parc_1977", "bill_gates_2004", "ibm_7090"],
        "boston_skyline",
        "1997", 1.2,
        "Macworld · Boston"
    ),
    living(
        5.54, "boston_skyline", "Macworld Boston — August 1997",
        label_at=6.0, tin="cut", zoom=1.09, pan=34, dark=0.06
    ),
    postcard(
        15.76, "wide_portrait",
        [("steve_jobs_wwdc07", "Steve Jobs returns to Apple"), ("steve_jobs_macworld", "90 days from bankruptcy")],
        [("AUGUST 1997", 16.3), ("90 days from bankruptcy", 19.9), ("Not Microsoft's enemy", 29.5)],
        tin="blurwash", foot="The speech nobody in Silicon Valley expected"
    ),
    plates(
        34.12, ["bill_gates_2004", "bill_gates_2010"],
        "THE ENEMY ON THE SCREEN",
        ["When Bill Gates appeared above the stage,", "the Apple faithful erupted in deafening boos."],
        tin="bfly"
    ),
    year_shot(
        45.94, "msft_aerial", "1955", 48.0, "right",
        ["BORN MONTHS APART", "Two rivals who built modern tech"],
        tin="blurwash"
    ),
    title(
        57.92, "THE OS WAR", "Bill Gates  vs.  Steve Jobs",
        tin="bfly", at=58.2, sub_at=59.5
    ),

    # --- ACT I: TWO BOYS, TWO WORLDS (64.72 - 188.28) ---
    living(
        64.72, "altair_8800", "Altair 8800 — January 1975",
        label_at=65.3, tin="blurwash", zoom=1.08, pan=-30, dark=0.08
    ),
    postcard(
        88.04, "hero_left",
        [("seattle_skyline", "Seattle, 1975"), ("floppy_disk", "Software over hardware")],
        [("MICRO-SOFT", 88.6), ("Harvard dropout, age 19", 91.5), ("Albuquerque & BASIC", 112.0)],
        tin="blurwash", foot="Bill Gates and Paul Allen saw the real fortune in code"
    ),
    plates(
        121.06, ["apple_garage", "apple_i"],
        "LOS ALTOS GARAGE, 1976",
        ["Steve Wozniak engineered the circuit boards.", "Steve Jobs obsessed over every curve and detail."],
        tin="bfly"
    ),
    living(
        129.04, "steve_wozniak", "Steve Wozniak — Apple Co-Founder",
        label_at=129.6, tin="blurwash", zoom=1.07, pan=26, dark=0.10
    ),
    year_shot(
        142.00, "apple_ii", "1977", 146.4, "left",
        ["APPLE II LAUNCH", "Computing for ordinary families"],
        tin="blurwash"
    ),
    postcard(
        155.22, "wide_portrait",
        [("apple_ii_2", "Closed, seamless integration"), ("floppy_sleeve", "Open software licensing")],
        [("TWO PHILOSOPHIES", 155.8), ("Jobs: total control", 161.2), ("Gates: total leverage", 174.3)],
        tin="blurwash", foot="Craftsmanship vs. distribution"
    ),

    # --- ACT II: XEROX PARC & THE IBM DEAL (188.28 - 325.42) ---
    title(
        188.28, "THE RAID", "Act II · Xerox PARC & IBM",
        tin="bfly", at=188.5, sub_at=189.7
    ),
    living(
        193.78, "xerox_parc_1977", "Xerox PARC — Palo Alto, 1979",
        label_at=194.3, tin="blurwash", zoom=1.08, pan=-32, dark=0.06
    ),
    postcard(
        199.22, "wide_portrait",
        [("engelbart_mouse", "Early prototype mouse"), ("xerox_alto", "Xerox Alto workstation")],
        [("INVENTING THE FUTURE", 199.8), ("Windows, icons, mouse", 202.0), ("Ethernet & laser print", 206.0)],
        tin="blurwash", foot="Xerox traded a tour for pre-IPO Apple stock"
    ),
    living(
        220.44, "xerox_mouse", "The Graphical User Interface",
        label_at=221.0, tin="blurwash", zoom=1.08, pan=28, dark=0.08
    ),
    plates(
        237.42, ["apple_lisa", "apple_lisa_2"],
        "LISA & THE MACINTOSH",
        ["First came the overpriced Lisa in 1983.", "Then Jobs took over a rebellious project: the Mac."],
        tin="bfly"
    ),
    year_shot(
        251.50, "ibm_7090", "1980", 252.0, "right",
        ["IBM KNOCKS ON THE DOOR", "One year to build the IBM PC"],
        tin="blurwash"
    ),
    postcard(
        271.68, "hero_left",
        [("ibm_pc_5150", "IBM PC 5150 — MS-DOS"), ("compaq_portable", "The clone explosion")],
        [("NON-EXCLUSIVE", 272.2), ("$75,000 for 86-DOS", 285.0), ("Owned the tollbooth", 321.5)],
        tin="blurwash", foot="The greatest business deal of the 20th century"
    ),
    living(
        304.00, "compaq_wordperfect", "IBM-Compatible Clones Multiply",
        label_at=304.6, tin="blurwash", zoom=1.07, pan=-28, dark=0.08
    ),

    # --- ACT III: MACINTOSH VS. WINDOWS (325.42 - 453.40) ---
    title(
        332.14, "THE BETRAYAL", "Act III · Macintosh vs. Windows",
        tin="bfly", at=332.4, sub_at=333.6
    ),
    living(
        337.74, "xerox_parc_1", "Silicon Valley — Late 1983",
        label_at=338.3, tin="blurwash", zoom=1.07, pan=30, dark=0.08
    ),
    year_shot(
        353.92, "xerox_parc_2", "1983", 354.5, "left",
        ["WINDOWS ANNOUNCED", "Two months before the Mac shipped"],
        tin="blurwash"
    ),
    plates(
        364.60, ["macintosh_128k"],
        "RICH NEIGHBOR XEROX",
        ["Jobs: 'You're ripping us off!'", "Gates: 'We both broke into Xerox's house.'"],
        tin="bfly"
    ),
    year_shot(
        398.22, "ibm_7090_used", "1984", 398.8, "right",
        ["BIG BROTHER & THE MAC", "Super Bowl ad — Jan 1984"],
        tin="blurwash", foot="The most iconic launch in marketing history"
    ),
    living(
        418.38, "john_sculley", "CEO John Sculley vs. Steve Jobs",
        label_at=428.0, tin="blurwash", zoom=1.08, pan=-24, dark=0.10
    ),
    plates(
        439.50, ["next_cube"],
        "1985 — JOBS OUSTED",
        ["The board sided with Sculley.", "Jobs resigned and founded NeXT in exile."],
        tin="bfly"
    ),

    # --- ACT IV: EMPIRE OF BEIGE BOXES (453.40 - 576.50) ---
    title(
        453.40, "THE EMPIRE", "Act IV · Windows Takes 90%",
        tin="bfly", at=453.6, sub_at=454.8
    ),
    living(
        479.68, "msft_sign", "Microsoft — Redmond, Washington",
        label_at=480.2, tin="blurwash", zoom=1.08, pan=28, dark=0.08
    ),
    postcard(
        498.18, "wide_portrait",
        [("msft_bldg92", "Windows 3.0, 3.1, and 95"), ("bill_gates_2018", "Richest man on Earth")],
        [("WINDOWS 95", 509.0), ("90% of all PCs", 528.0), ("Lines at midnight", 515.0)],
        tin="blurwash", foot="Microsoft colonized every office desk on the planet"
    ),
    living(
        539.54, "apple_infinite_sign", "Apple in Chaos — One Infinite Loop",
        label_at=540.1, tin="blurwash", zoom=1.07, pan=-28, dark=0.10
    ),
    plates(
        556.16, ["next_webserver"],
        "DECEMBER 1996",
        ["Apple paid $429 million to buy NeXT.", "Within months, Steve Jobs was back."],
        tin="bfly"
    ),

    # --- ACT V: 1997 TRUCE & ANTITRUST (576.50 - 698.60) ---
    year_shot(
        592.00, "apple_infinite_aerial", "1997", 595.2, "left",
        ["$150M MICROSOFT DEAL", "Office for Mac · IE default"],
        tin="blurwash"
    ),
    living(
        630.02, "doj_hq", "U.S. Department of Justice, 1998",
        label_at=630.6, tin="blurwash", zoom=1.08, pan=30, dark=0.08
    ),
    plates(
        646.52, ["steve_jobs_alt"],
        "U.S. VS. MICROSOFT",
        ["2000: breakup ordered, later overturned.", "Distracted, Redmond guarded its cash cow."],
        tin="bfly"
    ),
    postcard(
        675.64, "wide_portrait",
        [("imac_g3", "Bondi-blue iMac G3"), ("jony_ive", "Jony Ive — design lead")],
        [("70% LINE CUT", 679.5), ("Clone program killed", 683.6), ("End of beige boxes", 691.5)],
        tin="blurwash", foot="Jobs didn't waste a single second of that window"
    ),
    living(
        694.38, "imac_g3_lineup", "Beyond the Desktop",
        label_at=695.0, tin="blurwash", zoom=1.05, pan=20, dark=0.06
    ),

    # --- ACT VI: THE POCKET REVERSAL (698.60 - 836.56) ---
    postcard(
        698.60, "hero_left",
        [("ipod_2g", "iPod — 1,000 songs"), ("iphone_2g", "Original iPhone, 2007")],
        [("2001 TO 2007", 699.2), ("iPod & iTunes Store", 703.8), ("Vista delayed 5 years", 711.2)],
        tin="blurwash", foot="Secretly building something radical in Cupertino"
    ),
    # Dramatic GRID shatter transition into the 2007 iPhone launch!
    living(
        721.74, "steve_jobs_iphone", "January 9, 2007 — The iPhone Reveal",
        label_at=722.6, tin="grid", zoom=1.06, pan=22, dark=0.04
    ),
    postcard(
        744.64, "wide_portrait",
        [("blackberry_keys", "No physical keyboard"), ("steve_ballmer", "Steve Ballmer, CEO")],
        [("NO CHANCE", 753.8), ("$500 touchscreen phone", 750.5), ("Worst call in business", 761.5)],
        tin="blurwash", foot="Steve Ballmer laughed at the iPhone in 2007"
    ),
    living(
        764.64, "iphone_lineup", "The Next Billion Computers",
        label_at=765.2, tin="blurwash", zoom=1.08, pan=-28, dark=0.08
    ),
    year_shot(
        792.06, "wall_street_sign", "2010", 792.6, "left",
        ["MAY 2010 · WALL STREET", "Apple passes Microsoft in value"],
        tin="blurwash"
    ),
    plates(
        802.38, ["steve_jobs_2010", "nyse_facade"],
        "OCTOBER 2011",
        ["Steve Jobs passed away at age 56.", "One last quiet visit with Bill Gates in Palo Alto."],
        tin="bfly"
    ),

    # --- EPILOGUE: TWO EMPIRES (836.56 - 906.00) ---
    title(
        836.56, "BOTH WON", "Epilogue · Cloud & Mobile",
        tin="bfly", at=836.8, sub_at=838.0
    ),
    postcard(
        839.50, "wide_portrait",
        [("msft_ceos_trio", "Gates, Nadella & Ballmer"), ("satya_nadella", "Satya Nadella — Cloud & AI")],
        [("SECOND ACT", 842.6), ("Azure cloud & Office", 848.6), ("AI bet pays off", 853.6)],
        tin="blurwash", foot="Microsoft's historic turnaround under Satya Nadella"
    ),
    living(
        856.04, "apple_park_aerial", "Apple Park — Trillion-Dollar Era",
        label_at=856.6, tin="blurwash", zoom=1.07, pan=30, dark=0.06
    ),
    living(
        880.74, "apple_park_dusk", "Two Visions of the Modern World",
        label_at=881.3, tin="blurwash", zoom=1.06, pan=-22, dark=0.08
    ),
    endcard(
        902.00, "THE OS WAR", "Bill Gates  vs.  Steve Jobs"
    ),
]

# Avoid consecutive living shots at 856.04 -> 880.74 by making 872.62 a plates card!
# Fix cleanly:
shots[-2] = plates(
    872.62, ["apple_park_dusk"],
    "1955 — TWO VISIONS",
    ["Gates proved open licensing conquers the world.", "Jobs proved total integration redefines it."],
    tin="bfly"
)

shots.sort(key=lambda s: s["start"])
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else DURATION
    dur = s["end"] - s["start"]
    if dur <= 0.5:
        raise ValueError(f"Shot {i} ({s['type']}) too short: {dur:.2f}s at {s['start']}")

for i in range(1, len(shots)):
    a, b = shots[i - 1]["type"], shots[i]["type"]
    if a == b and not (a == "desk" and b == "living"):
        raise ValueError(f"Consecutive same shot type at index {i}: {a} -> {b}")

used = {}
def mark(name, shot_idx, stype, role):
    path = os.path.join(IMG_DIR, f"{name}.jpg")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing image: {path}")
    w, h = dim(name)
    if stype in ("living", "year") and w < h:
        raise ValueError(f"Portrait image {name} ({w}x{h}) used in {stype} shot {shot_idx}!")
    used.setdefault(name, []).append((shot_idx, stype, role))

for i, s in enumerate(shots):
    st = s["type"]
    if st == "desk":
        for p in s["prints"]:
            mark(p, i, st, "print")
        mark(s["target"], i, st, "target")
    elif st in ("living", "year"):
        mark(s["image"], i, st, "hero")
    elif st == "postcard":
        for p in s["photos"]:
            mark(p["img"], i, st, "photo")
    elif st == "plates":
        for p in s["plates"]:
            mark(p["img"], i, st, "plate")

# Check ASCII safety on postcard text
for i, s in enumerate(shots):
    if s["type"] == "postcard":
        for ln in s["lines"]:
            if not ln["text"].isascii():
                raise ValueError(f"Non-ASCII char in postcard {i}: {ln['text']}")

all_imgs = {os.path.splitext(f)[0] for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
unused = sorted(all_imgs - set(used.keys()))
dups = {k: v for k, v in used.items() if len(v) > 1}
print(f"Total shots: {len(shots)}, Duration: {DURATION:.1f}s")
print(f"Unique images used: {len(used)} / {len(all_imgs)}")
print(f"Unused images ({len(unused)}): {unused}")
print(f"Reused images ({len(dups)}):")
for k, v in dups.items():
    print(f"  {k}: {v}")
for k, v in dups.items():
    roles = {x[2] for x in v}
    if not ("print" in roles or "target" in roles):
        raise ValueError(f"Unexpected hero image reuse: {k} -> {v}")

avg_dur = sum(s["end"] - s["start"] for s in shots[:-1]) / (len(shots) - 1)
max_shot = max(shots[:-1], key=lambda s: s["end"] - s["start"])
min_shot = min(shots[:-1], key=lambda s: s["end"] - s["start"])
print(f"Avg shot: {avg_dur:.1f}s | Min: {min_shot['end']-min_shot['start']:.1f}s ({min_shot['type']}@{min_shot['start']}) | Max: {max_shot['end']-max_shot['start']:.1f}s ({max_shot['type']}@{max_shot['start']})")

cfg = {
    "title": "THE OPERATING SYSTEM WAR",
    "voiceover": "voiceover.mp3",
    "duration": DURATION,
    "stamp": ["SILICON VALLEY", "1975"],
    "music": {
        "epic_from": 592.00,
        "silence": [
            [57.30, 57.92],
            [187.65, 188.28],
            [331.50, 332.14],
            [452.75, 453.40],
            [721.10, 721.74],
            [835.95, 836.56],
        ],
    },
    "music_db": -16,
    "shots": shots,
}

out_path = os.path.join(PROJ, "shots.json")
with open(out_path, "w") as f:
    json.dump(cfg, f, indent=2)
print(f"Wrote {out_path}")
