#!/usr/bin/env python3
"""The World Today — a one-page front page for Sunday 29 November 2026.

Draws the whole day's world news into a single dense 1024x1024 image
with Pillow. Every item below was checked against a source dated
29 November 2026; late-evening developments are included, and the
final Spanish election count replaces the early figures that were
circulating in the morning. Pillow plus the standard library only —
no network, no clock, no randomness — so two runs write identical
bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
FONTS = "/usr/share/fonts/truetype/dejavu"
BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(BASE, "entry.png")

PAPER = (246, 241, 231)
INK = (20, 20, 20)
CRIMSON = (163, 22, 33)
STEEL = (32, 69, 95)
MUTED = (111, 106, 94)
WASH = (236, 228, 210)
EDGE = (48, 48, 48)

LEADS = [
    ("SPAIN TURNS RIGHT",
     "Feijóo's People's Party wins 132 seats and Vox 52, giving the "
     "right 184 of 350 — enough to govern. Sánchez concedes after "
     "eight years in office."),
    ("TESLA, SPACEX NEAR $3.4TN UNION",
     "The two Musk companies are negotiating an all-stock merger "
     "worth about $3.4 trillion, with a deal possible by year end. "
     "Tesla holders want a premium of 20% or more."),
    ("PAKISTAN TROOPS HEAD FOR RIYADH",
     "Islamabad sends soldiers to defend Saudi Arabia after Houthi "
     "strikes on Jeddah's port and Saudi gas plants, the first move "
     "under the August defence pact."),
]

SECTIONS = [
    ("EUROPE", [
        ("Spain's final count: PP 132, Vox 52",
         "Socialists fall to 116 as the right takes 184 seats; with "
         "Navarre's UPN the bloc holds 186, ten over the line."),
        ("Europe's right hails the result",
         "Trump, Meloni, Le Pen and Milei all welcome the outcome as "
         "the EU's last big centre-left government falls."),
        ("Russia claims 1,246 drones downed",
         "Moscow reports its largest overnight tally yet; strikes "
         "across Ukraine kill at least 10, seven of them in Nizhyn."),
        ("Zelensky offers a front-line truce",
         "Kyiv says it will halt fighting along the current line, "
         "but Moscow wants a deal that goes further."),
        ("Berlin passes 2027 budget",
         "The Bundestag approves the spending plan with about 12bn "
         "euros set aside for Ukraine next year."),
        ("Swiss loosen arms export rules",
         "Voters back selling weapons to Western states by a narrow "
         "margin; a ban on loud fireworks passes too."),
        ("Georgia marches for Europe",
         "Tens of thousands fill Tbilisi a year after the government "
         "froze its EU membership bid."),
        ("Tirana clashes for a second day",
         "Students demanding the prime minister resign fight police "
         "with tear gas and water cannon; at least 30 are hurt."),
        ("Crete sees record migrant day",
         "About 2,000 people reach the island in a day, the most "
         "this year; over 1,000 are rescued at sea."),
    ]),
    ("MIDDLE EAST", [
        ("Three tankers hit mines in Hormuz",
         "Iran says a third ship struck a mine in the strait as the "
         "US blockade of Iranian ports grinds on."),
        ("Saudis down missiles aimed at Riyadh",
         "The coalition says it intercepted three Houthi missiles "
         "headed for the capital and the Eastern Province."),
        ("Eisenkot quits unity talks",
         "The former army chief walks out after two hours with "
         "Netanyahu, rejecting a rotating premiership."),
        ("Gaza force pilot gets the nod",
         "Israel's caretaker cabinet approves a trial deployment of "
         "the international stabilisation force."),
        ("MSF mourns two staff killed in Gaza",
         "An Israeli strike on a clinic kills two of the charity's "
         "workers; the UN chief says he is shocked."),
        ("Death sentence sought in West Bank",
         "Prosecutors ask for the first execution under the new law "
         "as settlers attack Palestinians near Ramallah."),
        ("Eight nations press for Gaza vote",
         "France, Britain, Canada and five others call for "
         "Palestinian elections in early 2027."),
        ("US rejects Iran's tanker claims",
         "Central Command dismisses Tehran's account of seized "
         "tankers and a carrier attack as the standoff deepens."),
    ]),
    ("ASIA-PACIFIC", [
        ("Taiwan's DPP nearly doubles its turf",
         "The ruling party gains ground in local polls while the KMT "
         "keeps Taipei; voters also back ending the nuclear-free "
         "policy."),
        ("Beijing: reunification unstoppable",
         "China renews its call after the DPP's gains; Taipei "
         "answers with a plea for pragmatism and talks."),
        ("Kim to visit China, Beijing says",
         "North Korea's leader will make a state visit at Xi's "
         "invitation, his first in years."),
        ("Kamchatka shaken by 6.7 quake",
         "A deep tremor strikes near Petropavlovsk at 1.15am local "
         "time; no damage or tsunami is reported."),
        ("Myanmar air raids kill 60-plus",
         "Strikes hit a wedding, a market and a school in Shan, "
         "Rakhine and Magway, opposition groups say."),
        ("Afghan school blast kills 10",
         "An explosion outside a school in Kunar kills 10 pupils "
         "and wounds 110; a mining store is blamed."),
        ("Duterte's trial opens on Monday",
         "The 81-year-old former president faces crimes-against-"
         "humanity charges at the ICC over his drug war."),
        ("Two killed in Bangladesh clashes",
         "Awami League supporters die before ex-PM Hasina's planned "
         "return; 120 Border Guard platoons deploy."),
    ]),
    ("THE AMERICAS", [
        ("Giants rally, Jets end 12-year wait",
         "New York beats Indianapolis 34-30 on a 67-yard punt "
         "return; the Jets win 23-12 at Miami for the first time "
         "since 2014."),
        ("Storms cut power to 800,000",
         "Thanksgiving-week weather knocks out electricity across "
         "the US East, Midwest and West, snarling travel."),
        ("OpenAI countersues Apple",
         "The AI firm accuses Apple of stealing trade secrets "
         "through an ex-employee; Apple had sued first."),
        ("Nvidia chips surface in China",
         "Court papers place Blackwell chips at a site tied to "
         "Alice Huang; Congress calls in Jensen Huang."),
        ("SpaceX rejects Starlink claim",
         "The company calls a report that Iran used its satellites "
         "against US forces 'patently false'."),
        ("Honduras bus crash kills nine",
         "A bus plunges into a ravine near Siguatepeque after "
         "hitting another vehicle; 28 people are hurt."),
        ("El Niño floods swamp the Andes",
         "Rivers burst their banks in northern Peru and Ecuador; "
         "at least 34 have died in Ecuador since late August."),
        ("Falklands drilling gets the go-ahead",
         "A sea tribunal throws out Argentina's bid to stop the Sea "
         "Lion project; drilling can proceed."),
    ]),
    ("AFRICA", [
        ("Ebola deaths pass 6,000",
         "DR Congo's toll reaches 6,025 deaths and 12,254 cases; "
         "satellite images hint the true count is higher."),
        ("A newborn beats Ebola",
         "Two-week-old Hema survives after being born in a "
         "treatment centre where his mother died of the virus."),
        ("Rwanda rolls out HIV jab",
         "Lenacapavir, two injections a year, launches at BK Arena "
         "in Kigali; free doses start on 1 December."),
        ("Uganda tests mRNA Ebola vaccine",
         "Africa's first trial of an mRNA jab against the "
         "Bundibugyo strain begins in Kampala."),
        ("South Sudan vote sign-up extended",
         "Voter registration runs a third extra week before the "
         "country's first national election, set for February."),
        ("Sudan drones kill 14 civilians",
         "Strikes in West Kordofan are blamed on army drones, the "
         "Kordofan Observatory says."),
        ("Sudan army retakes Samsour",
         "Government troops seize the Blue Nile town after fighting "
         "the RSF and its allies."),
        ("Mashaba takes Johannesburg",
         "Herman Mashaba is voted mayor in a deal with the ANC "
         "after years of shaky coalitions."),
    ]),
    ("MONEY & MARKETS", [
        ("Nvidia on downgrade watch",
         "S&P flags governance worries at the AI giant; the stock "
         "is still 26% down for November despite a 20% weekly "
         "rally."),
        ("OPEC+ leaves 2027 quotas blank",
         "Ministers end Sunday's meeting with no output targets "
         "for next year after Iraq blocks the capacity review; a "
         "decision is due in June."),
        ("S&P turns negative on France",
         "The A+ rating holds but the outlook sours over the "
         "budget deficit and political deadlock."),
        ("US seizes a $5.9bn bank",
         "Regulators shut United Fidelity Bank, the largest "
         "American bank failure since 2024."),
        ("Iran's rial hits a record low",
         "The dollar passes three million rials on the open "
         "market; the central bank promises to step in."),
        ("Binance theft blamed on Pyongyang",
         "About $6.3bn vanishes in minutes in a hack "
         "investigators link to North Korea."),
    ]),
    ("SPORT & SCIENCE", [
        ("Antonelli wins the Qatar GP",
         "Kimi Antonelli leads a Mercedes one-two in Lusail, "
         "beating team-mate Russell in the season finale."),
        ("Palmeiras lift the Libertadores",
         "The Brazilians edge Estudiantes 1-0 in the final to "
         "claim a fourth South American crown."),
        ("Italy keep the Davis Cup",
         "Musetti stars as Italy beat Spain 2-1 in Bologna for a "
         "fourth straight title, without Sinner."),
        ("France take rugby's new crown",
         "France edge South Africa 40-34 at Twickenham, scoring "
         "after full time to win the first Nations Championship."),
        ("New Zealand stretch Test lead",
         "The hosts lead India by 174 in Christchurch, Ravindra "
         "and Conway unbeaten at the close of day three."),
        ("Boca take the Sudamericana",
         "Boca Juniors beat Atletico Mineiro 2-0 in Barranquilla "
         "to lift the Copa Sudamericana."),
    ]),
]

BRIEFS = [
    "Japan's births rise for the first time in 11 years, helped by more marriages.",
    "Dangote eyes a refinery listing that could value the plant at about $47bn.",
    "The Dakar Biennale opens its 16th edition under the theme of 'antifragility'.",
    "Ireland beat Australia 38-14 to take fifth in the Nations Championship.",
    "Laos leaves the UN's least-developed list after decades on it.",
    "Pakistan's second astronaut returns home from a Chinese mission.",
    "Webb spots a near-pristine galaxy shining from 13 billion years ago.",
    "Britain's welfare department goes offline after a cyberattack.",
    "Victoria's Coalition wins the state election in Australia.",
    "Measles deaths fall to a record low, the WHO says, as vaccines save lives.",
]

DAYLINE = [
    ("OVERNIGHT", "A 6.7 quake shakes Kamchatka; Russia says it downed 1,246 drones."),
    ("MORNING", "Spain votes, Taiwan counts its local polls, and Rwanda launches its HIV jab."),
    ("MIDDAY", "Pakistan's troops set off for Riyadh; OPEC+ ends its meeting with no 2027 quotas."),
    ("AFTERNOON", "The final Spanish count lands: PP 132, PSOE 116, Vox 52; Eisenkot ends unity talks."),
    ("EVENING", "Antonelli wins in Qatar, Italy keep the Davis Cup, and Palmeiras lift the Libertadores."),
]

N_SECTIONS = sum(len(items) for _, items in SECTIONS)
N_ALL = N_SECTIONS + len(BRIEFS)


def load_font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def fit_words(drw, text, fnt, width):
    """Split text into lines that fit inside width, word by word."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if drw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paint_header(drw):
    title = load_font("DejaVuSerif-Bold.ttf", 54)
    drw.text((PAGE_W // 2, 6), "THE WORLD TODAY", font=title,
             fill=INK, anchor="ma")
    drw.rectangle([28, 78, PAGE_W - 28, 80], fill=EDGE)
    strap = load_font("DejaVuSans-Bold.ttf", 14)
    drw.text((PAGE_W // 2, 86),
             "SUNDAY 29 NOVEMBER 2026  |  %d STORIES  |  THE FULL DAY"
             % N_ALL, font=strap, fill=CRIMSON, anchor="ma")
    drw.rectangle([28, 108, PAGE_W - 28, 110], fill=EDGE)


def paint_leads(drw, top):
    """Three lead stories in washed boxes across the sheet."""
    margin, gap = 28, 12
    box_w = (PAGE_W - 2 * margin - 2 * gap) // 3
    head_f = load_font("DejaVuSans-Bold.ttf", 13)
    body_f = load_font("DejaVuSans.ttf", 10)
    tall = 0
    for head, body in LEADS:
        need = 12
        need += len(fit_words(drw, head, head_f, box_w - 16)) * 15
        need += len(fit_words(drw, body, body_f, box_w - 16)) * 13
        tall = max(tall, need)
    for i, (head, body) in enumerate(LEADS):
        x = margin + i * (box_w + gap)
        drw.rectangle([x, top, x + box_w, top + tall], fill=WASH,
                      outline=EDGE, width=1)
        cy = top + 6
        for line in fit_words(drw, head, head_f, box_w - 16):
            drw.text((x + 8, cy), line, font=head_f, fill=CRIMSON)
            cy += 15
        for line in fit_words(drw, body, body_f, box_w - 16):
            drw.text((x + 8, cy), line, font=body_f, fill=INK)
            cy += 13
    return top + tall + 8


def story_block_height(drw, items, width, head_f, head_step,
                       body_f, body_step):
    total = 21
    for head, body in items:
        total += len(fit_words(drw, head, head_f, width)) * head_step
        total += len(fit_words(drw, body, body_f, width)) * body_step
        total += 1
    return total


def paint_section(drw, x, top, width, name, items, head_f, head_step,
                  body_f, body_step, bar_f):
    drw.rectangle([x, top, x + width, top + 16], fill=STEEL)
    drw.text((x + 6, top + 2), name, font=bar_f, fill=(255, 255, 255))
    cy = top + 20
    for head, body in items:
        for line in fit_words(drw, head, head_f, width):
            drw.text((x, cy), line, font=head_f, fill=INK)
            cy += head_step
        for line in fit_words(drw, body, body_f, width):
            drw.text((x, cy), line, font=body_f, fill=INK)
            cy += body_step
        cy += 1
    return cy


def paint_columns(drw, top, floor_y):
    margin, gap = 28, 14
    col_w = (PAGE_W - 2 * margin - 2 * gap) // 3
    bar_f = load_font("DejaVuSans-Bold.ttf", 11)
    piles = [[SECTIONS[0], SECTIONS[4]],
             [SECTIONS[1], SECTIONS[2]],
             [SECTIONS[3], SECTIONS[5], SECTIONS[6]]]
    for size in (9.5, 9.0, 8.5, 8.0, 7.5):
        head_f = load_font("DejaVuSans-Bold.ttf", 10)
        body_f = load_font("DejaVuSans.ttf", size)
        needed = []
        for pile in piles:
            tall = sum(story_block_height(drw, items, col_w, head_f,
                                          10.5, body_f, size + 1.0) + 4
                       for _, items in pile)
            needed.append(tall)
        if max(needed) <= floor_y - top:
            break
    else:
        raise SystemExit("columns overflow even at 7.5pt body: %s"
                         % needed)
    for ci, pile in enumerate(piles):
        x = margin + ci * (col_w + gap)
        cy = top
        for name, items in pile:
            cy = paint_section(drw, x, cy, col_w, name, items,
                               head_f, 10.5, body_f, size + 1.0, bar_f)
            cy += 4
    return floor_y


def paint_briefs(drw, top):
    head_f = load_font("DejaVuSans-Bold.ttf", 12)
    body_f = load_font("DejaVuSans.ttf", 9.5)
    drw.rectangle([28, top, PAGE_W - 28, top + 22], fill=WASH,
                  outline=EDGE)
    drw.text((36, top + 4), "IN BRIEF", font=head_f, fill=CRIMSON)
    cy = top + 26
    joined = "  |  ".join(BRIEFS)
    for line in fit_words(drw, joined, body_f, PAGE_W - 56):
        drw.text((28, cy), line, font=body_f, fill=INK)
        cy += 12
    return cy + 4


def paint_dayline(drw, top):
    head_f = load_font("DejaVuSans-Bold.ttf", 11)
    body_f = load_font("DejaVuSans.ttf", 9)
    drw.text((28, top), "THE DAY, HOUR BY HOUR",
             font=head_f, fill=CRIMSON)
    cy = top + 15
    joined = "  ·  ".join("%s — %s" % (tag, text)
                          for tag, text in DAYLINE)
    for line in fit_words(drw, joined, body_f, PAGE_W - 56):
        drw.text((28, cy), line, font=body_f, fill=INK)
        cy += 11
    return cy


def paint_footer(drw, top):
    fnt = load_font("DejaVuSans.ttf", 9)
    drw.text((PAGE_W // 2, top),
             "Checked against sources dated 29 November 2026: Reuters, "
             "BBC, AP, AFP, Al Jazeera, NYT, UPI.",
             font=fnt, fill=MUTED, anchor="ma")


def render():
    sheet = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    drw = ImageDraw.Draw(sheet)
    paint_header(drw)
    y = paint_leads(drw, 118)
    paint_columns(drw, y, 832)
    y = paint_briefs(drw, 838)
    y = paint_dayline(drw, y + 4)
    if y > 1000:
        raise SystemExit("dayline ends at y=%d, past the footer" % y)
    paint_footer(drw, 1006)
    sheet.save(TARGET, format="PNG", optimize=True)
    size = os.path.getsize(TARGET)
    print("wrote %s (%d bytes, %d stories: %d section + %d brief)"
          % (TARGET, size, N_ALL, N_SECTIONS, len(BRIEFS)))
    if size > 1048576:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % size)


if __name__ == "__main__":
    render()
