import urllib.request, urllib.parse, json, re, time, io, os
from PIL import Image, ImageDraw

OUT_DIR = "/home/antigravity/Documents/Documentary/os_war/img"
CREDITS_PATH = "/home/antigravity/Documents/Documentary/os_war/credits.json"
os.makedirs(OUT_DIR, exist_ok=True)

WANT = {
    "steve_jobs_2010": "Steve Jobs Headshot 2010-CROP.jpg",
    "steve_jobs_wwdc07": "Steve Jobs WWDC07.jpg",
    "steve_jobs_iphone": "Steve Jobs presents iPhone.jpg",
    "steve_jobs_macworld": "Stevejobs Macworld2005.jpg",
    "steve_jobs_alt": "Steve Jobs.jpg",
    "steve_wozniak": "Steve Wozniak (37620295636).jpg",
    "bill_gates_2004": "Bill Gates 2004.jpg",
    "bill_gates_2010": "Bill Gates in 2010.jpg",
    "bill_gates_2018": "Bill Gates 2018.jpg",
    "msft_ceos_trio": "Satya Nadella, CEO of Microsoft, with former CEOs Bill Gates, and Steve Ballmer.jpg",
    "satya_nadella": "Satya Nadella (cropped).jpg",
    "steve_ballmer": "Steve Ballmer.jpg",
    "paul_allen": "Paul Allen 2011.jpg",
    "john_sculley": "John Sculley.jpg",
    "jony_ive": "Jonathan Ive 2009.jpg",
    "altair_8800": "Altair 8800 at the Computer History Museum, cropped.jpg",
    "apple_garage": "Apple Garage.jpg",
    "apple_i": "Apple I computer.jpg",
    "apple_ii": "Apple II, 1977, Computer History Museum.jpg",
    "apple_ii_2": "Apple II 2.jpg",
    "apple_lisa": "Apple Lisa (2).jpg",
    "apple_lisa_2": "Apple LISA 2 (1984).jpg",
    "macintosh_128k": "Computer macintosh 128k, 1984 (all about Apple onlus).jpg",
    "imac_g3": "IMac G3.JPG",
    "imac_g3_lineup": "IMac G3 mid 2001 rev side lineup.jpg",
    "ipod_2g": "IPod second generation-2007-07-29.jpg",
    "iphone_2g": "Apple iPhone 2G 8GB (10).jpg",
    "iphone_lineup": "3frontiphoneviews.jpg",
    "next_cube": "NeXTcube computer (1990) - Computer History Museum.jpg",
    "next_webserver": "NeXTcube first webserver.JPG",
    "xerox_parc_1": "Xerox PARC 01.jpg",
    "xerox_parc_2": "Xerox PARC 02.jpg",
    "xerox_parc_1977": "Xerox PARC in 1977.jpg",
    "xerox_alto": "Xerox Alto.jpg",
    "engelbart_mouse": "Douglas Engelbart's prototype mouse - Computer History Museum.jpg",
    "xerox_mouse": "Xerox Alto mouse - Computer History Museum.jpg",
    "ibm_pc_5150": "Ibm pc 5150.jpg",
    "ibm_pc_inside": "Ibm 5150 inthebox edit.jpg",
    "compaq_portable": "Compaq Portable 1.jpg",
    "compaq_wordperfect": "Compaq Portable and Wordperfect.JPG",
    "ibm_7090": "IBM 7090 computer.jpg",
    "ibm_7090_used": "IBM 7090 Computer Data Processing System being Used (23 0003702).jpg",
    "msft_bldg92": "Building92microsoft.jpg",
    "msft_aerial": "Aerial Microsoft West Campus August 2009.jpg",
    "msft_sign": "Microsoft sign closeup.jpg",
    "apple_infinite_aerial": "Apple Infinite Loop Aerial.jpg",
    "apple_infinite_sign": "Apple 1 Infinite Loop.JPG",
    "apple_park_aerial": "Aerial view of Apple Park.jpg",
    "apple_park_dusk": "Apple Park dusk aerial.jpg",
    "doj_hq": "U.S. Department of Justice headquarters, August 12, 2006.jpg",
    "seattle_skyline": "Seattle skyline 2021.jpg",
    "boston_skyline": "Boston skyline (5173948387) crop.jpg",
    "nyse_facade": "New York Stock Exchange Facade 2015.jpg",
    "wall_street_sign": "Wall Street Sign NYC.jpg",
    "blackberry_keys": "BlackBerry Torch QWERTZ Keyboard.jpg",
    "floppy_disk": "5.25 inch floppy disk drive (52098472479).jpg",
    "floppy_sleeve": "5.25 inch floppy disk in sleeve.jpg",
}

def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
UA = {"User-Agent": "vintage-documentary-skill/1.0 (educational history video)"}

titles_list = list(WANT.values())
by_norm = {("File:" + v).replace("_", " "): k for k, v in WANT.items()}
meta_map = {}

# Query metadata in batches of 30 (only 2 API requests total!)
for i in range(0, len(titles_list), 30):
    batch = titles_list[i:i+30]
    q = {
        "action": "query", "format": "json",
        "titles": "|".join("File:" + t for t in batch),
        "prop": "imageinfo", "iiprop": "url|size|extmetadata",
        "iiurlwidth": "1280", "redirects": "1"
    }
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)
    for attempt in range(5):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
            data = json.loads(raw)
            break
        except Exception as e:
            print(f"Batch {i} attempt {attempt+1} err: {e}")
            time.sleep(8 * (attempt + 1))
    else:
        continue
    # Map normalized/redirected titles back to our keys
    norm_map = {x["to"]: x["from"] for x in data.get("query", {}).get("normalized", [])}
    redir_map = {x["to"]: x["from"] for x in data.get("query", {}).get("redirects", [])}
    for p in data.get("query", {}).get("pages", {}).values():
        t = p.get("title", "")
        orig = t
        for _ in range(4):
            orig = redir_map.get(orig, norm_map.get(orig, orig))
        key = by_norm.get(orig.replace("_", " "))
        if not key:
            key = by_norm.get(t.replace("_", " "))
        if key and "imageinfo" in p:
            meta_map[key] = (t[5:], p["imageinfo"][0])
    time.sleep(2.0)

print(f"Resolved metadata for {len(meta_map)} / {len(WANT)} files")
credits = json.load(open(CREDITS_PATH)) if os.path.exists(CREDITS_PATH) else {}

for key, (title, ii) in meta_map.items():
    dest = os.path.join(OUT_DIR, f"{key}.jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        print(f"SKIP {key} (exists)")
        continue
    dl_url = ii.get("thumburl") or ii.get("url")
    for attempt in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(dl_url, headers=UA), timeout=45).read()
            im = Image.open(io.BytesIO(b)).convert("RGB")
            if im.width > 1600:
                im = im.resize((1600, int(im.height * 1600 / im.width)), Image.LANCZOS)
            im.save(dest, quality=90)
            md = ii.get("extmetadata", {})
            credits[key] = {
                "file": title,
                "licence": clean(md.get("LicenseShortName", {}).get("value", "")),
                "author": clean(md.get("Artist", {}).get("value", "")),
                "source": ii.get("descriptionurl", ""),
                "size": list(im.size),
            }
            print(f"OK   {key:24s} {im.size[0]:4d}x{im.size[1]:<4d}  {credits[key]['licence']}")
            break
        except Exception as e:
            if "429" in str(e):
                time.sleep(8 * (attempt + 1))
            else:
                print(f"FAIL {key} ({dl_url[:60]}): {e}")
                break
    time.sleep(0.6)

json.dump(credits, open(CREDITS_PATH, "w"), indent=1, ensure_ascii=False)
print(f"\nSaved {len(credits)} images to credits.json")
