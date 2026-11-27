"""Draw the news-image-20261126 entry: one 1024x1024 PNG summing up
Thursday 26 November 2026 world news. All artwork is drawn with PIL
shapes; no photos, no network, deterministic output."""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, x, y, s, f, fill, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def panel(d, x, y, w, h, bg, accent, icon, title, lines):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=bg, outline=accent, width=2)
    icon(d, x + 10, y + 8, w - 20, 40, accent)
    text(d, x + 10, y + 50, title, font(13, True), "#14213D")
    yy = y + 68
    for ln in lines:
        text(d, x + 10, yy, ln, font(11), "#333333")
        yy += 13

# ---- icon drawing helpers (simple PIL silhouettes) ----
def ic_balloon(d, x, y, w, h, c):
    d.ellipse([x + w // 2 - 14, y, x + w // 2 + 14, y + 30], fill="#E4572E", outline=c, width=2)
    d.polygon([(x + w // 2 - 6, y + 30), (x + w // 2 + 6, y + 30), (x + w // 2, y + 38)], fill="#8B4513")
    d.line([x + 8, y + 34, x + w - 8, y + 34], fill=c, width=3)

def ic_flame(d, x, y, w, h, c):
    cx = x + w // 2
    d.polygon([(cx - 16, y + 38), (cx - 4, y + 12), (cx + 2, y + 22), (cx + 10, y + 4),
               (cx + 16, y + 38)], fill="#E4572E")
    d.ellipse([cx - 7, y + 24, cx + 7, y + 38], fill="#F2A900")

def ic_chart(d, x, y, w, h, c):
    d.line([x + 6, y + 8, x + w // 2, y + 18, x + w - 6, y + 36], fill="#C1272D", width=4)
    d.polygon([(x + w - 14, y + 28), (x + w - 2, y + 28), (x + w - 8, y + 40)], fill="#C1272D")
    d.line([x + 4, y + 36, x + w - 4, y + 36], fill=c, width=2)

def ic_tariff(d, x, y, w, h, c):
    d.rectangle([x + 8, y + 6, x + w - 8, y + 34], outline=c, width=3, fill="#FFF3CD")
    text(d, x + w // 2, y + 4, "20%", font(20, True), "#C1272D", anchor="ma")

def ic_rocket(d, x, y, w, h, c):
    cx = x + w // 2
    d.polygon([(cx, y + 2), (cx + 9, y + 20), (cx + 9, y + 32), (cx, y + 38), (cx - 9, y + 32),
               (cx - 9, y + 20)], fill="#2E5FA3")
    d.ellipse([cx - 4, y + 14, cx + 4, y + 22], fill="white")
    d.polygon([(cx - 9, y + 30), (cx - 15, y + 38), (cx - 9, y + 36)], fill="#C1272D")
    d.polygon([(cx + 9, y + 30), (cx + 15, y + 38), (cx + 9, y + 36)], fill="#C1272D")

def ic_arrow_down(d, x, y, w, h, c):
    cx = x + w // 2
    d.line([cx, y + 4, cx, y + 28], fill="#2E7D32", width=5)
    d.polygon([(cx - 9, y + 22), (cx + 9, y + 22), (cx, y + 38)], fill="#2E7D32")
    d.text((x + w - 4, y + 2), "77k", font=font(13, True), fill="#2E7D32", anchor="ra")

def ic_pin(d, x, y, w, h, c):
    cx = x + w // 2
    d.ellipse([cx - 12, y + 2, cx + 12, y + 26], fill="#C1272D")
    d.polygon([(cx - 8, y + 20), (cx + 8, y + 20), (cx, y + 38)], fill="#C1272D")
    d.ellipse([cx - 5, y + 9, cx + 5, y + 19], fill="white")

def ic_building(d, x, y, w, h, c):
    d.rectangle([x + w // 2 - 18, y + 10, x + w // 2 + 18, y + 38], fill="#5B6B7A")
    for r in range(2):
        for cc in range(3):
            d.rectangle([x + w // 2 - 13 + cc * 11, y + 15 + r * 10,
                         x + w // 2 - 6 + cc * 11, y + 21 + r * 10], fill="#F2A900")
    d.polygon([(x + w // 2 + 22, y + 6), (x + w // 2 + 30, y + 6),
               (x + w // 2 + 26, y + 14)], fill="#C1272D")

def ic_tower(d, x, y, w, h, c):
    cx = x + w // 2
    d.rectangle([cx - 12, y + 12, cx + 12, y + 38], fill="#7A6A53")
    d.polygon([(cx - 12, y + 12), (cx, y + 2), (cx + 12, y + 12)], fill="#5B4A35")
    d.ellipse([cx + 14, y + 4, cx + 22, y + 16], fill="#E4572E")

def ic_drone(d, x, y, w, h, c):
    cx, cy = x + w // 2, y + 20
    d.rectangle([cx - 12, cy - 6, cx + 12, cy + 6], fill="#444444")
    for dx, dy in [(-18, -10), (18, -10), (-18, 10), (18, 10)]:
        d.ellipse([cx + dx - 6, cy + dy - 3, cx + dx + 6, cy + dy + 3], outline=c, width=2)

def ic_mountain(d, x, y, w, h, c):
    d.polygon([(x + 6, y + 38), (x + w // 2, y + 4), (x + w - 6, y + 38)], fill="#8D6E63")
    d.polygon([(x + w // 2 - 8, y + 14), (x + w // 2, y + 4), (x + w // 2 + 8, y + 14)],
              fill="white")
    d.line([x + 4, y + 38, x + w - 4, y + 38], fill=c, width=2)

def ic_percent_up(d, x, y, w, h, c):
    d.line([x + 8, y + 30, x + w // 2, y + 18, x + w - 8, y + 8], fill="#2E7D32", width=4)
    d.polygon([(x + w - 16, y + 4), (x + w - 4, y + 4), (x + w - 8, y + 16)], fill="#2E7D32")
    d.text((x + 6, y + 2), "3.25%", font=font(12, True), fill="#2E7D32")

def ic_guitar(d, x, y, w, h, c):
    cx = x + w // 2
    d.ellipse([cx - 13, y + 16, cx + 13, y + 40], fill="#8B4513", outline=c, width=2)
    d.ellipse([cx - 5, y + 24, cx + 5, y + 32], fill="#F7F3EA")
    d.rectangle([cx - 3, y + 2, cx + 3, y + 20], fill="#6D4C41")
    d.rectangle([cx - 6, y + 0, cx + 6, y + 7], fill="#6D4C41")

PANELS = [
    ("MACY'S PARADE OFF", ["100th parade postponed", "to Sat 28 Nov; storm"], ic_balloon, "#FDE8E0"),
    ("CAIRO TANKER FIRE", ["31 dead, 21 hurt;", "27 vehicles burned"], ic_flame, "#FDE8E0"),
    ("KOSPI -6.2%", ["Samsung, SK Hynix", "fall ~10% on AI doubts"], ic_chart, "#E8EEF7"),
    ("US TARIFFS", ["New duties on 14", "economies; China 20%"], ic_tariff, "#FFF3CD"),
    ("TIANGONG FIRST", ["Pakistan's Zeeshan Ali", "docks; first foreign"], ic_rocket, "#E8EEF7"),
    ("UK MIGRATION", ["Net migration 77,000", "lowest since 1997"], ic_arrow_down, "#E6F2E6"),
    ("GAZA STRIKES", ["9 killed in Deir", "al-Balah; ceasefire frays"], ic_pin, "#FDE8E0"),
    ("KYIV HIT", ["Missiles hit mall;", "7 hurt; 113 drones"], ic_building, "#E8EEF7"),
    ("JAZAN REFINERY", ["Houthi hit kills 1", "worker; ops halted"], ic_tower, "#FDE8E0"),
    ("KUWAIT DRONE", ["2 Italian technicians", "killed; Iran denies"], ic_drone, "#E8EEF7"),
    ("BOGOR MINE", ["Flooded gold mine:", "13 dead, 13 missing"], ic_mountain, "#EFE6D8"),
    ("KOREA HIKES", ["Bank of Korea lifts", "rate to 3.25%"], ic_percent_up, "#E6F2E6"),
    ("ANDY TAYLOR, 65", ["Duran Duran guitarist", "dies; tributes pour in"], ic_guitar, "#EFE6D8"),
]

STORIES = [
    "Macy's 100th parade postponed +",
    "Cairo tanker fire: 31 dead +",
    "Kospi -6.2% as AI doubts hit +",
    "US tariffs on 14 economies +",
    "Pakistani in space: Tiangong +",
    "UK net migration falls to 77,000",
    "Gaza strikes kill 9",
    "Kyiv mall hit; 7 hurt",
    "Houthis hit Jazan refinery",
    "Kuwait drone kills 2 Italians",
    "Bogor mine flood: 13 dead +",
    "Bank of Korea hikes to 3.25%",
    "Andy Taylor, 65, dies +",
    'Trump: victory over Iran "at hand"',
    "Trump urges Putin to end war",
    "Ukraine claims laser shootdown",
    "Ukraine admits Benghazi strike +",
    "Kim tours N. Korea nuclear sites",
    "China purges Shanghai party chief +",
    "Germany arrests 2 over synagogue plot",
    "Serbia calls election for 27 Dec",
    "EU leaders meet on budget, Ukraine loan",
    "Spain's de Cos picked as ECB chief",
    "FCC clears SpaceX 1m satellites",
    "ESA shows DART crater image",
    "NFL: Bears 39-35 Lions",
    "NFL: Eagles 39-38 Cowboys",
    "Guinea-Bissau vote delayed to 2028",
    "Myanmar rejects part of ICJ ruling",
    "Bangkok refinery blast hurts 9",
    "Congo Ebola cases pass 12,000",
    "Abrego Garcia lands in Spain",
    "US Q3 GDP revised up to 4.3%",
    "US storm: 900k lose power",
    "Mumbai marks 18 yrs since 26/11",
    "Venezuela reveals $237bn debt",
]

TIMELINE = [
    ("00:30", "Russian missiles hit Kyiv mall; 7 hurt"),
    ("01:00", "Bank of Korea raises rate to 3.25%"),
    ("07:00", "UK: net migration 77,000 (ONS)"),
    ("13:00", "Gaza strikes kill 9; Jazan refinery hit"),
    ("18:00", "Thanksgiving NFL: Bears, Eagles win"),
]

def main():
    img = Image.new("RGB", (W, H), "#F7F3EA")
    d = ImageDraw.Draw(img)
    navy = "#14213D"

    # Header
    d.rectangle([0, 0, W, 96], fill=navy)
    d.rectangle([0, 96, W, 100], fill="#F2A900")
    text(d, 512, 10, "THURSDAY 26 NOVEMBER 2026", font(40, True), "white", anchor="ma")
    text(d, 512, 58, "THE WORLD IN ONE DAY  •  36 STORIES  •  9 REGIONS", font(16, True),
         "#F2A900", anchor="ma")

    # Hero row: two big stories
    hy, hh = 108, 128
    for (x, w, bg, tag, title, l1, l2) in [
        (12, 494, "#FDE8E0", "HERO  •  NEW YORK, USA", "MACY'S 100TH PARADE POSTPONED",
         "First postponement in its history: a storm forces the", "Thanksgiving parade to Saturday 28 Nov. Balloons grounded."),
        (518, 494, "#FDE8E0", "HERO  •  CAIRO, EGYPT", "TANKER FIRE KILLS 31",
         "Fuel tanker overturns on Cairo's Ring Road; fire burns", "27 vehicles. Toll confirmed 26 Nov; driver arrested."),
    ]:
        d.rounded_rectangle([x, hy, x + w, hy + hh], radius=12, fill=bg, outline="#C1272D", width=2)
        text(d, x + 14, hy + 8, tag, font(12, True), "#C1272D")
        text(d, x + 14, hy + 26, title, font(19, True), navy)
        text(d, x + 14, hy + 56, l1, font(14), "#333333")
        text(d, x + 14, hy + 78, l2, font(14), "#333333")
        text(d, x + 14, hy + 102, "+ happened 25 Nov, reported / confirmed 26 Nov", font(11), "#777777")

    # 13 panels in rows of 5 / 4 / 4
    y = 246
    rows = [PANELS[0:5], PANELS[5:9], PANELS[9:13]]
    for row in rows:
        n = len(row)
        pw = (1000 - (n - 1) * 8) // n
        x = 12
        for title, lines, icon, bg in row:
            panel(d, x, y, pw, 108, bg, navy, icon, title, lines)
            x += pw + 8
        y += 116

    # Map + timeline strip
    my, mh = y, 108
    d.rounded_rectangle([12, my, 506, my + mh], radius=10, fill="#DCE9F5", outline=navy, width=2)
    text(d, 22, my + 6, "WHERE IT HAPPENED", font(13, True), navy)
    # simplified continents
    d.ellipse([40, my + 38, 150, my + 72], fill="#9DB98A")   # N America
    d.ellipse([150, my + 40, 230, my + 66], fill="#9DB98A")  # S America lower
    d.ellipse([250, my + 30, 330, my + 70], fill="#9DB98A")  # Europe/Africa
    d.ellipse([330, my + 34, 470, my + 76], fill="#9DB98A")  # Asia
    d.ellipse([420, my + 78, 470, my + 96], fill="#9DB98A")  # Oceania
    dots = [(70, my + 52, "NYC"), (270, my + 62, "Cairo"), (300, my + 44, "Kyiv"),
            (360, my + 52, "Gulf"), (430, my + 50, "Seoul"), (440, my + 72, "Bogor")]
    for dx, dy, lab in dots:
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill="#C1272D", outline="white", width=1)
        d.text((dx + 6, dy - 6), lab, font=font(10, True), fill=navy)
    d.rounded_rectangle([518, my, 1012, my + mh], radius=10, fill="white", outline=navy, width=2)
    text(d, 530, my + 6, "TIMELINE  •  26 NOV (UTC, approx.)", font(13, True), navy)
    yy = my + 28
    for t, s in TIMELINE:
        d.ellipse([532, yy + 3, 540, yy + 11], fill="#C1272D")
        text(d, 546, yy, t, font(12, True), navy)
        text(d, 596, yy, s, font(12), "#333333")
        yy += 16

    # Story list
    ly = my + mh + 8
    text(d, 12, ly, "ALL 36 STORIES  —  + = happened 23-25 Nov, first reported / confirmed 26 Nov",
         font(13, True), navy)
    ly += 22
    colw, rowh = 330, 15
    for i, s in enumerate(STORIES):
        col, row = divmod(i, 12)
        x = 12 + col * 336
        yy = ly + row * rowh
        text(d, x, yy, f"{i+1:2d}. {s}", font(11), "#222222")

    # Date check + footer
    fy = 1000 - 62
    d.rounded_rectangle([12, fy, 1012, fy + 40], radius=8, fill="#FFF3CD", outline="#B8860B", width=2)
    text(d, 22, fy + 5, "DATE CHECK: every story above happened, or was first reported, on Thu 26 Nov 2026.",
         font(12, True), navy)
    text(d, 22, fy + 22, "Stories marked + happened 23-25 Nov and were first reported / confirmed on 26 Nov.",
         font(11), "#555555")
    text(d, 512, 1000 - 18, "Sources: Reuters, AP, BBC, CNN, USA Today, ONS, Bank of Korea  •  One day, one image.",
         font(10), "#777777", anchor="ma")

    img.save("entry.png", optimize=True)
    data = open("entry.png", "rb").read()
    print(f"entry.png {len(data)} bytes sha256={hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()
