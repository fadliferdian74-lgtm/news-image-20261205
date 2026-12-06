"""The locked story list for the 5 December 2026 broadsheet.

Researched and locked on 6 December 2026 from wire outlets (Reuters,
BBC, AP, AFP, CNN, Xinhua) and ISW assessments, cross-checked against
Dec 5 roundups. Date discipline: the EVENT date governs, not the report
date — anything that happened or was first reported on 3–4 December is
out of the 33 and named in DATE CHECK instead.

Two verified facts honoured here: the MI6 figure is 0.3% of Ukrainian
territory taken this year (CNN's printed 0.03% is a typo), and the Fort
Hood firing squad was 14 soldiers (not 13).
"""

EDITION = {
    "date_line": "SATURDAY 5 DECEMBER 2026",
    "kicker": "THE WORLD ON ONE PAGE",
    "counters": "33 STORIES · 4 CONTINENTS · EVERY STORY SOURCED",
}

DAY_IN_UTC = [
    ("03:59", "Tianwen-2 samples asteroid Kamo'oalewa"),
    ("08:00", "Gambia polls open — 1,146,474 registered"),
    ("12:00", "Russian blitz toll reaches 12 across Ukraine"),
    ("15:50", "Fujian tunnel fire breaks out, Friday night"),
    ("17:00", "Gambia polls close; results due Sunday"),
    ("19:17", "Fort Hood execution, 1:17 p.m. CT"),
    ("21:00", "Third night of missiles over Riyadh"),
]

DAY_IN_NUMBERS = [
    ("123 + 25", "drones and missiles in the blitz"),
    ("600,000+", "Russian troops killed, MI6 says"),
    ("14", "soldiers in the firing squad"),
    ("26", "killed in the Fujian tunnel fire"),
    ("1,146,474", "registered voters in The Gambia"),
    ("12", "Gaza camps flooded overnight"),
]

# n, scene, place, headline, body, ribbon, chip, sources.
PANELS = [
    {
        "n": 1, "scene": "blast", "place": "KYIV",
        "headline": "Russia's overnight blitz kills at least 12",
        "body": "Russia fired 123 drones and 25 cruise missiles overnight; "
                "ballistic missiles hit Kyiv and the Kaniv dam.",
        "ribbon": "123 DRONES + 25 MISSILES",
        "chip": "CONFIRMED", "sources": "REUTERS · ISW",
    },
    {
        "n": 2, "scene": "gavel", "place": "FORT HOOD, TEXAS",
        "headline": "Fort Hood shooter executed by firing squad",
        "body": "Nidal Hasan, 56, was executed by a 14-soldier firing squad "
                "— the first US military execution in 65 years.",
        "ribbon": "14 SOLDIERS · 1:17 P.M.",
        "chip": "CONFIRMED", "sources": "CNN · REUTERS · USA TODAY",
    },
    {
        "n": 3, "scene": "summit", "place": "DOHA",
        "headline": "MI6 chief: 600,000 Russians killed; war 'not working'",
        "body": "Blaise Metreweli told the Doha Forum total casualties exceed "
                "1.6 million — while Russia took only 0.3% of Ukraine.",
        "ribbon": "600,000+ KILLED · 0.3%",
        "chip": "CONFIRMED", "sources": "CNN · AP",
    },
    {
        "n": 4, "scene": "mine", "place": "REKO DIQ, PAKISTAN",
        "headline": "Reko Diq siege ends in blood: 8 hostages dead",
        "body": "Pakistan's army ended the siege at Barrick's copper-and-gold "
                "mine: 8 hostages and all 7 gunmen killed; 1,000 evacuated.",
        "ribbon": "8 HOSTAGES DEAD · 1,000 EVACUATED",
        "chip": "CONFIRMED", "sources": "AP · REUTERS · BBC",
    },
    {
        "n": 5, "scene": "jet", "place": "STRAIT OF HORMUZ",
        "headline": "F-16 down near Hormuz; pilot rescued by sea drone",
        "body": "The jet crashed Friday; on Saturday an unmanned vessel "
                "rescued the pilot off Oman as a friendly-fire inquiry opened.",
        "ribbon": "1 JET DOWN · PILOT SAFE",
        "chip": "CONFIRMED", "sources": "XINHUA · ISW · CBS",
    },
    {
        "n": 6, "scene": "missile", "place": "RIYADH",
        "headline": "Houthis hit Saudi port; a third night over Riyadh",
        "body": "A Houthi missile hit Farasan Port's pier; Saudi defences "
                "intercepted another missile and a drone over the capital.",
        "ribbon": "3RD NIGHT OVER RIYADH",
        "chip": "CONFIRMED", "sources": "ISW · AFP · CBS",
    },
    {
        "n": 7, "scene": "fire", "place": "FUJIAN, CHINA",
        "headline": "Tunnel fire in China kills 26, most on a bus",
        "body": "A truck tyre caught fire in the Jikeng Tunnel around midnight; "
                "smoke trapped 58 vehicles and killed 26 people.",
        "ribbon": "26 DEAD · 58 VEHICLES",
        "chip": "CONFIRMED", "sources": "XINHUA · AP · AFP",
    },
    {
        "n": 8, "scene": "asteroid", "place": "SPACE · 03:59 UTC",
        "headline": "China's Tianwen-2 samples an 18-metre asteroid",
        "body": "The probe collected samples from Kamo'oalewa (2016 HO3) — "
                "the smallest body ever sampled; China is third to do it.",
        "ribbon": "18 METRES · 03:59 UTC",
        "chip": "CONFIRMED", "sources": "XINHUA · SPACENEWS",
    },
    {
        "n": 9, "scene": "storm", "place": "GAZA",
        "headline": "Storms flood 12 Gaza camps; meningitis spreads",
        "body": "Overnight storms flooded 12 displacement camps, affecting "
                "more than 4,000 people, as meningitis cases rise to 570.",
        "ribbon": "12 CAMPS · 4,000 FLOODED",
        "chip": "CONFIRMED", "sources": "AL JAZEERA · WHO",
    },
    {
        "n": 10, "scene": "vote", "place": "BANJUL, THE GAMBIA",
        "headline": "The Gambia votes: Barrow seeks a third term",
        "body": "More than 1.14 million Gambians voted as incumbent Adama "
                "Barrow seeks a controversial third term; results due Sunday.",
        "ribbon": "1,146,474 VOTERS",
        "chip": "CONFIRMED", "sources": "AFP · REUTERS",
    },
    {
        "n": 11, "scene": "tree", "place": "ZAPORIZHZHIA",
        "headline": "Drone hits children at Zaporizhzhia Christmas tree",
        "body": "Two Russian FPV drones struck a crowd at a New Year's tree "
                "in Artists Square, wounding six — a girl of 2 and her brother.",
        "ribbon": "6 WOUNDED · AGES 2 + 1",
        "chip": "CONFIRMED", "sources": "ISW · UKRAINIAN POLICE",
    },
    {
        "n": 12, "scene": "stadium", "place": "MANCHESTER",
        "headline": "United end the wait: 3–1 over Coventry",
        "body": "Manchester United's first league win since August — after "
                "protesting fans delayed kick-off by 95 minutes.",
        "ribbon": "3–1 · FIRST WIN SINCE AUGUST",
        "chip": "CONFIRMED", "sources": "AP · BBC SPORT",
    },
    {
        "n": 13, "scene": "pitch", "place": "LONDON",
        "headline": "Chelsea thrash 10-man Liverpool 3–0",
        "body": "Caicedo's early header, Barcola sent off on the hour, and "
                "late goals from Emegha and Estêvão at Stamford Bridge.",
        "ribbon": "3–0 · 10-MAN LIVERPOOL",
        "chip": "CONFIRMED", "sources": "AP · BBC SPORT",
    },
]

# (number, one-line headline, sources) — REPORTED items are framed as
# claims in the headline itself.
ONE_LINERS = [
    (14, "Ukraine downs all 25 cruise missiles, 92 of 123 drones — but no ballistic missile stopped.", "ISW"),
    (15, "Operation Whale frees 37 settlements; Russia's November losses near 70,000.", "ISW"),
    (16, "Ukraine hit 40 Russian oil and military sites in 50 days, its drone chief says.", "UATV"),
    (17, "EU says Russia's systematic attacks on civilians could be war crimes.", "EU · REUTERS"),
    (18, "West asks Moscow to name a date for four-party peace talks.", "ISW"),
    (19, "JD Vance meets Qatari and Emirati officials to coordinate channels with Iran.", "AUGERTON"),
    (20, "Saudi coalition orders evacuation of a Houthi energy site west of Sanaa before retaliatory strikes.", "ISW"),
    (21, "IRGC claims five tankers hit near Hormuz — reported, not verified.", "IRGC VIA CBS"),
    (22, "Tanker struck by unknown projectile 18 nautical miles off Fujairah; crew safe.", "UKMTO"),
    (23, "Ebola cases cross 12,500, with 6,166 deaths, Africa CDC reports (reported).", "AFRICA CDC"),
    (24, "South Sudan voter registration closes with 2,862,400 registered (reported).", "NEC"),
    (25, "Belgium's PM calls coalition talks for Monday to avoid a government collapse.", "REUTERS"),
    (26, "AfD seeks its first state premier in Saxony-Anhalt.", "REUTERS"),
    (27, "Greek tax portal taken offline by a cyberattack.", "OPEN CHRONICLE"),
    (28, "Nuclear weapons ban treaty ends first review: elimination “the only guarantee”.", "NEWS OBSERVATORY"),
    (29, "Trump pardons Billie Holiday posthumously and renames a California forest for John Wayne (reported).", "ECLI"),
    (30, "Aston Villa come from 3–0 down to draw 3–3 with Crystal Palace.", "AP"),
    (31, "Hull end Bournemouth's 12-match unbeaten run with a 2–0 win.", "XINHUA"),
    (32, "Hezbollah announces further protests (reported).", "OPEN CHRONICLE"),
    (33, "UN chief floats a Hormuz-for-enrichment swap idea (reported).", "WISDOM"),
]

# (panel number, lon, lat) — pin 8 sits over Beijing for the CNSA story.
PINS = [
    (1, 30.5, 50.45), (2, -97.8, 31.1), (3, 51.5, 25.3),
    (4, 62.5, 29.1), (5, 56.5, 26.5), (6, 46.7, 24.7),
    (7, 119.6, 26.1), (8, 116.4, 39.9), (9, 34.5, 31.5),
    (10, -16.6, 13.5), (11, 35.2, 47.8), (12, -2.2, 53.5),
    (13, -0.1, 51.5),
]

REGION_COUNTS = "EUROPE 4 · MIDDLE EAST 4 · ASIA 3 · AFRICA 1 · NORTH AMERICA 1"

# Everything below happened or was first reported on 3–4 December.
# Each appears in Dec 5 roundups — that is why it is named here.
DATE_CHECK = [
    "Sarov blast (5 killed)", "US payrolls −6,000", "Nvidia slide",
    "RBI hike", "Bolton sentence", "Waltz named press secretary",
    "Cuba leaflets", "Tunisia boat", "Yoon sentence cut",
    "Ralph Siegel dies", "Cognition $3B raise", "Qwen4 release",
    "Lagarde to WEF", "EU €1.79B to Ukraine", "Papua toll 62",
    "Friday market close", "Nigeria Plateau attacks",
    "Boston refugee ruling",
]
