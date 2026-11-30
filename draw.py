#!/usr/bin/env python3
"""Front page for Sunday 29 November 2026.

Renders one dense newspaper image of the day's world news with
Pillow, from the story list baked into this file. Standard library
plus Pillow only; no network, no randomness, no clock reads, so
repeated runs produce byte-identical PNGs. Each story was checked
against a source dated 29 November 2026.
"""
import os

from PIL import Image, ImageDraw, ImageFont

SHEET_W, SHEET_H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "entry.png")

NEWSROOM = (252, 250, 243)
BLACK = (16, 16, 16)
SCARLET = (168, 24, 24)
NAVY = (22, 52, 84)
GREY = (96, 93, 86)
TINT = (243, 236, 220)
RULE = (44, 44, 44)

TOP_STORIES = [
    ("SPAIN SWINGS RIGHT",
     "People's Party 133 seats, Vox 52: the right wins a majority and "
     "Pedro Sanchez concedes after eight years as prime minister."),
    ("PAKISTAN TROOPS TO SAUDI ARABIA",
     "Islamabad sends soldiers to defend the kingdom after Houthi "
     "strikes on Jeddah port and Saudi gas sites."),
    ("EBOLA DEATHS PASS 6,000",
     "DR Congo's outbreak is its deadliest on record; a newborn baby "
     "survives after being born in a treatment centre."),
]

PAGES = [
    ("EUROPE & UKRAINE", [
        ("Spain's right wins a majority",
         "PP 133 seats, Socialists 115, Vox 52; Sanchez concedes a "
         "'sad night' as turnout hits its highest in decades."),
        ("Russia downs 1,246 drones",
         "Moscow reports its biggest overnight drone tally; strikes "
         "across Ukraine kill at least 10 people."),
        ("Kremlin blames Europe for stall",
         "Peskov says European states hinder peace by refusing direct "
         "talks and demanding troops to police a deal."),
        ("Zelensky open to front-line truce",
         "Kyiv says it is ready for a ceasefire along the current "
         "front line, but Putin wants to go further."),
        ("Swiss ease arms exports",
         "Voters back selling weapons to 36 Western states, even at "
         "war; loud fireworks are banned in the same vote."),
        ("Georgia rallies for the EU",
         "Tens of thousands march in Tbilisi on the anniversary of "
         "the government halting its EU accession bid."),
        ("Tirana protests turn violent",
         "Students demanding Rama quit clash with police for a second "
         "day; tear gas, water cannon, at least 30 hurt."),
        ("Crete hit by migrant surge",
         "About 2,000 migrants reach the island in a day, the most "
         "this year; over 1,000 are rescued at sea."),
    ]),
    ("MIDDLE EAST", [
        ("Pakistan sends troops to Riyadh",
         "First deployment under the August defence pact with Saudi "
         "Arabia and Turkey after Houthi attacks on Jeddah."),
        ("Two tankers hit mines in Hormuz",
         "Iran says the ships struck naval mines as the US blockade "
         "of Iranian ports continues."),
        ("Eisenkot walks out on Netanyahu",
         "The ex-army chief rejects a rotating premiership after a "
         "two-hour meeting; no further talks are planned."),
        ("Gaza force pilot approved",
         "Israel's caretaker cabinet backs a trial deployment of the "
         "international stabilisation force for Gaza."),
        ("MSF demands accountability",
         "The charity says an Israeli strike killed two of its staff "
         "at a Gaza clinic; the UN chief voices shock."),
        ("Death penalty sought in West Bank",
         "Prosecutors seek the first death sentence under the new "
         "law; settlers attack Palestinians near Ramallah."),
        ("Eight states want Gaza vote",
         "France, Britain, Canada and five others call for "
         "Palestinian elections in early 2027."),
    ]),
    ("ASIA-PACIFIC", [
        ("Taiwan: DPP gains, KMT holds Taipei",
         "The ruling party nearly doubles its local areas; voters "
         "also back ending the nuclear-free policy."),
        ("China: reunification unstoppable",
         "Beijing renews its call after the DPP's gains; Taipei "
         "urges a pragmatic approach and dialogue."),
        ("Myanmar strikes kill 60-plus",
         "Airstrikes hit a wedding venue, a market and a school in "
         "Shan, Rakhine and Magway, opposition groups say."),
        ("Afghan school blast kills 10",
         "An explosion outside a school in Kunar kills 10 pupils "
         "and wounds 110; a mining depot is blamed."),
        ("Duterte trial opens on Monday",
         "The ex-president, 81, faces crimes against humanity "
         "charges at the ICC over his drug war."),
        ("Two dead in Bangladesh clashes",
         "Awami League supporters are killed before ex-PM Hasina's "
         "planned return; 120 Border Guard platoons deploy."),
        ("11 miners killed in Balochistan",
         "Gunmen abduct and kill 11 coal miners in Kohlu; no group "
         "claims the attack."),
        ("Japan births rise after 11 years",
         "Births climb for the first time in over a decade, helped "
         "by more marriages in 2024."),
    ]),
    ("AMERICAS", [
        ("Giants rally past Colts",
         "A 67-yard punt return TD lifts New York from 10 down in "
         "the fourth; the Jets win at Miami for the first time in "
         "12 years."),
        ("SpaceX denies Starlink claim",
         "The firm calls a report that Iran used Starlink against "
         "US forces 'patently false' and demands a retraction."),
        ("OpenAI countersues Apple",
         "OpenAI accuses Apple of stealing trade secrets through a "
         "former employee; Apple had sued first."),
        ("Nvidia chips found in China",
         "Court filings show Blackwell chips at a Chinese site tied "
         "to Alice Huang; Congress summons Jensen Huang."),
        ("Honduras bus crash kills nine",
         "A bus falls into a ravine near Siguatepeque after hitting "
         "another vehicle; 28 people are hurt."),
        ("El Niño floods hit Andes coast",
         "Rivers overflow in northern Peru and Ecuador; at least 34 "
         "have died in Ecuador since late August."),
        ("Falklands oil drilling cleared",
         "A sea tribunal rejects Argentina's bid to halt the Sea "
         "Lion project; drilling can go ahead."),
        ("Albanese lands in Mexico",
         "Costa Rica bars the UN rapporteur on security grounds; "
         "she is welcomed in Mexico City instead."),
    ]),
    ("AFRICA", [
        ("Ebola toll passes 6,000",
         "Government data put DR Congo deaths at 6,025 with 12,254 "
         "cases; satellite images suggest the true toll is higher."),
        ("Newborn survives Ebola",
         "Two-week-old Hema lives after being born in a treatment "
         "centre where his mother died of the virus."),
        ("Uganda trials mRNA Ebola jab",
         "Africa's first trial of an mRNA vaccine against the "
         "Bundibugyo strain begins in Kampala."),
        ("Sudan drones kill 14 civilians",
         "Strikes in West Kordofan are blamed on army drones by the "
         "Kordofan Observatory."),
        ("Sudan army takes Samsour",
         "Government forces seize the Blue Nile town after battles "
         "with the RSF and its allies."),
        ("Mashaba wins Johannesburg",
         "Herman Mashaba is elected mayor in a deal with the ANC "
         "after years of unstable coalitions."),
        ("Dangote refinery eyes IPO",
         "Africa's richest man plans a listing that could value the "
         "refinery at about $47bn."),
        ("Dakar Biennale opens",
         "The 16th edition of Africa's big contemporary art show "
         "opens under the theme of 'antifragility'."),
    ]),
    ("ECONOMY & MARKETS", [
        ("Stocks rally as oil slides",
         "Shanghai gains 3.73% and the S&P 500 1.6% as Brent falls "
         "21% on the month to $90.84."),
        ("S&P cuts France's outlook",
         "The A+ rating stays but the outlook turns negative; "
         "France has slipped into recession."),
        ("US bank seized: $5.9bn",
         "Regulators shut United Fidelity Bank, the biggest US bank "
         "failure since 2024."),
        ("Iran rial hits record low",
         "The dollar passes 3 million rials on the open market; "
         "the central bank says it will intervene."),
        ("OPEC+ set to hold output",
         "Producers are expected to keep supply steady as a row "
         "over 2027 quotas delays decisions."),
        ("Binance hack blamed on Pyongyang",
         "About $6.3bn is taken in minutes; North Korea is named "
         "as the suspect behind the theft."),
    ]),
    ("SCIENCE, TECH & SPORT", [
        ("Antonelli wins Qatar GP",
         "Kimi Antonelli beats Mercedes team-mate Russell in Lusail "
         "and offers him the win; the team says no."),
        ("Palmeiras lift Libertadores",
         "The Brazilians beat Estudiantes 1-0 in the final for a "
         "fourth Copa Libertadores title."),
        ("Italy win Davis Cup again",
         "Italy beat Spain 2-1 in Bologna for a fourth straight "
         "Davis Cup, without Jannik Sinner."),
        ("France take rugby crown",
         "France beat South Africa 40-34 at Twickenham to win the "
         "first Nations Championship."),
        ("Measles deaths at record low",
         "The WHO says worldwide measles deaths have fallen to a "
         "historic low; vaccines saved 60m lives since 2000."),
    ]),
]

ALSO_RAN = [
    "Estonia closes its last bus link with Russia on 1 December.",
    "Iran warns Iraq over border crossings as US pressure grows.",
    "Signs point to Kim Jong Un visiting China in early December.",
    "South Korea launches a rescue after two ships collide off Incheon.",
    "A warehouse fire sends black smoke over Hong Kong's Tsing Yi.",
    "Laos graduates from the UN's least developed country list.",
    "Pakistan's second astronaut returns from a Chinese mission.",
    "Webb finds a near-pristine galaxy from 13 billion years ago.",
    "Britain's welfare department goes offline after a cyberattack.",
    "Belgium orders Google to halt its AI data centre build.",
    "The US builds only a tenth of the power lines it needs.",
    "Victoria's Coalition wins the state election in Australia.",
]

DAYLINE = [
    ("OVERNIGHT", "Russia reports 1,246 drones downed; strikes kill at least 10 in Ukraine."),
    ("MORNING", "Spain votes; Taiwan results confirm DPP gains; Duterte's trial opens Monday."),
    ("MIDDAY", "Pakistan troops head to Saudi Arabia; Swiss voters ease arms exports."),
    ("AFTERNOON", "Eisenkot ends unity talks; the Ebola toll passes 6,000 in DR Congo."),
    ("EVENING", "Antonelli wins the Qatar GP; Palmeiras lift the Copa Libertadores."),
]

N_SECTION = sum(len(items) for _, items in PAGES)
N_TOTAL = N_SECTION + len(ALSO_RAN)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(drw, text, fnt, width):
    """Greedy word wrap into lines no wider than width."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if drw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def draw_masthead(drw):
    title = font("DejaVuSerif-Bold.ttf", 60)
    drw.text((SHEET_W // 2, 8), "WORLD NEWS", font=title, fill=BLACK,
             anchor="ma")
    drw.rectangle([30, 84, SHEET_W - 30, 86], fill=RULE)
    strap = font("DejaVuSans-Bold.ttf", 15)
    drw.text((SHEET_W // 2, 92),
             "SUNDAY 29 NOVEMBER 2026  |  ONE DAY, EVERY REGION  |  "
             "%d STORIES" % N_TOTAL,
             font=strap, fill=SCARLET, anchor="ma")
    drw.rectangle([30, 114, SHEET_W - 30, 116], fill=RULE)


def draw_leads(drw, top):
    """Three lead stories in tinted boxes across the sheet."""
    edge, gap = 30, 12
    box_w = (SHEET_W - 2 * edge - 2 * gap) // 3
    head_f = font("DejaVuSans-Bold.ttf", 14)
    body_f = font("DejaVuSans.ttf", 10)
    tall = 0
    for head, body in TOP_STORIES:
        need = 12
        need += len(wrap(drw, head, head_f, box_w - 16)) * 16
        need += len(wrap(drw, body, body_f, box_w - 16)) * 14
        tall = max(tall, need)
    for i, (head, body) in enumerate(TOP_STORIES):
        x = edge + i * (box_w + gap)
        drw.rectangle([x, top, x + box_w, top + tall], fill=TINT,
                      outline=RULE, width=1)
        cy = top + 6
        for line in wrap(drw, head, head_f, box_w - 16):
            drw.text((x + 8, cy), line, font=head_f, fill=SCARLET)
            cy += 16
        for line in wrap(drw, body, body_f, box_w - 16):
            drw.text((x + 8, cy), line, font=body_f, fill=BLACK)
            cy += 14
    return top + tall + 8


def section_height(drw, items, width, head_f, head_step, body_f, body_step):
    total = 20
    for head, body in items:
        total += len(wrap(drw, head, head_f, width)) * head_step
        total += len(wrap(drw, body, body_f, width)) * body_step
        total += 2
    return total


def draw_section(drw, x, top, width, name, items, head_f, head_step,
                 body_f, body_step, bar_f):
    drw.rectangle([x, top, x + width, top + 17], fill=NAVY)
    drw.text((x + 6, top + 2), name, font=bar_f, fill=(255, 255, 255))
    cy = top + 21
    for head, body in items:
        for line in wrap(drw, head, head_f, width):
            drw.text((x, cy), line, font=head_f, fill=BLACK)
            cy += head_step
        for line in wrap(drw, body, body_f, width):
            drw.text((x, cy), line, font=body_f, fill=BLACK)
            cy += body_step
        cy += 2
    return cy


def draw_columns(drw, top, floor_y):
    edge, gap = 30, 14
    col_w = (SHEET_W - 2 * edge - 2 * gap) // 3
    bar_f = font("DejaVuSans-Bold.ttf", 12)
    piles = [[PAGES[0], PAGES[4]],
             [PAGES[1], PAGES[2]],
             [PAGES[3], PAGES[5], PAGES[6]]]
    for size in (9.5, 9.0, 8.5, 8.0, 7.5):
        head_f = font("DejaVuSans-Bold.ttf", 10)
        body_f = font("DejaVuSans.ttf", size)
        needed = []
        for pile in piles:
            tall = sum(section_height(drw, items, col_w, head_f, 10.5,
                                      body_f, size + 1.0) + 4
                       for _, items in pile)
            needed.append(tall)
        if max(needed) <= floor_y - top:
            break
    else:
        raise SystemExit("columns overflow even at 7.5pt body: %s" % needed)
    for ci, pile in enumerate(piles):
        x = edge + ci * (col_w + gap)
        cy = top
        for name, items in pile:
            cy = draw_section(drw, x, cy, col_w, name, items,
                              head_f, 10.5, body_f, size + 1.0, bar_f)
            cy += 4
    return floor_y


def draw_briefs(drw, top):
    head_f = font("DejaVuSans-Bold.ttf", 12)
    body_f = font("DejaVuSans.ttf", 9.5)
    drw.rectangle([30, top, SHEET_W - 30, top + 2], fill=RULE)
    cy = top + 6
    drw.text((30, cy), "ALSO IN BRIEF", font=head_f, fill=SCARLET)
    cy += 17
    joined = "  \u2022  ".join(ALSO_RAN)
    for line in wrap(drw, joined, body_f, SHEET_W - 60):
        drw.text((30, cy), line, font=body_f, fill=BLACK)
        cy += 12
    return cy + 6


def draw_dayline(drw, top):
    head_f = font("DejaVuSans-Bold.ttf", 12)
    body_f = font("DejaVuSans.ttf", 9)
    drw.rectangle([30, top, SHEET_W - 30, top + 20], fill=TINT,
                  outline=RULE)
    drw.text((38, top + 3), "THE DAY IN UTC", font=head_f, fill=SCARLET)
    cy = top + 24
    joined = "  |  ".join("%s  %s" % (tag, text) for tag, text in DAYLINE)
    for line in wrap(drw, joined, body_f, SHEET_W - 60):
        drw.text((30, cy), line, font=body_f, fill=BLACK)
        cy += 12
    return cy


def draw_footer(drw, top):
    fnt = font("DejaVuSans.ttf", 9)
    drw.text((SHEET_W // 2, top),
             "Every event happened, or was first reported, on 29 November "
             "2026. Sources: Reuters, BBC, AP, AFP, Al Jazeera, NYT.",
             font=fnt, fill=GREY, anchor="ma")


def build():
    sheet = Image.new("RGB", (SHEET_W, SHEET_H), NEWSROOM)
    drw = ImageDraw.Draw(sheet)
    draw_masthead(drw)
    y = draw_leads(drw, 124)
    draw_columns(drw, y, 834)
    y = draw_briefs(drw, 840)
    y = draw_dayline(drw, y + 4)
    if y > 1002:
        raise SystemExit("dayline ends at y=%d, past the footer" % y)
    draw_footer(drw, 1006)
    sheet.save(OUT_PATH, format="PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    print("wrote %s (%d bytes, %d stories: %d section + %d brief)"
          % (OUT_PATH, size, N_TOTAL, N_SECTION, len(ALSO_RAN)))
    if size > 1048576:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % size)


if __name__ == "__main__":
    build()
