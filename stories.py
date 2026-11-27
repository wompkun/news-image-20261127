# stories.py — News data for "The World in One Day — Friday 27 November 2026".
#
# Researched 27 Nov 2026 from the morning wires and headline pages
# (BBC, Reuters, AP, CNN, NYT, Adobe, NRF — see SOURCES_LINE).
# Every story happened or was first reported on Friday 27 November
# 2026 (UTC), or in the overnight hours that are 27 Nov in Asia.
# Events first reported earlier live in DATE_CHECK_LEFT_OUT, never
# as news. 40 stories: 3 leads + 10 illustrated (4-13) + 27 briefs.
#
# NUMBERS is the single source of truth for every numeric token on
# the page. No figure may be printed anywhere unless it appears in
# NUMBERS (or is the date itself, a story number, or a UTC hour).
# Tag meanings: REPORTED = as reported by the named source;
# CLAIM = one side's claim, not independently verified;
# FORECAST = a projection, not a result; OFFICIALS = official statement.

DATE_LINE = "FRIDAY 27 NOVEMBER 2026"
TITLE = "THE WORLD IN ONE DAY"
STORY_COUNT = 40
REGIONS = ["MIDDLE EAST", "EUROPE", "AMERICAS", "ASIA", "AFRICA",
           "OCEANIA", "WORLD"]

HEADLINE_STRIP = ("DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT "
                  "\u2014 TEHRAN DENIES ROLE")

# --- single source of truth for every number on the page -------------
NUMBERS = {
    "kuwait_dead": "2",            # Italians killed in Kuwait strike
    "gaza_killed": "10",           # killed in Gaza strikes
    "hamas_month": "80",           # Hamas fighters killed in past month
    "black_friday_online": "12.9",  # $bn Adobe Black Friday forecast
    "black_friday_growth": "9.2%",  # YoY growth of that forecast
    "holiday_trillion": "1",       # $tn NRF holiday sales, first time
    "brent": "94.71",             # Brent crude $/barrel
    "wti": "84.03",               # WTI crude $/barrel
    "f16_package": "621.9",        # $m F-16 support package for Ukraine
    "uk_migration_year": "1997",   # UK migration lowest since
    "rodgers_starts": "10",        # Rodgers starts for Pittsburgh
    "chess_game": "3",             # Game 3 of the chess championship
    "ibiza_tonnes": "7,000",       # tonnes on the capsized tanker
    "eu_loan": "49",               # $bn EU loan for Ukraine debated
    "grain_ships": "2",            # grain ships hit near Odesa
    "grain_tonnes": "100,000",     # tonnes of grain aboard
    "bok_rate": "3.25%",           # Bank of Korea rate after hike
    "bok_hike": "25",              # basis points of the hike
    "brazil_monthly": "0.22%",     # Brazil mid-Nov CPI, monthly
    "brazil_yearly": "4.64%",      # Brazil mid-Nov CPI, yearly
    "guinea_election": "2028",     # Guinea-Bissau elections moved to
    "depardieu_year": "2018",      # year of the alleged assault
    "aus_open": "2027",            # Australian Open year Sinner misses
    "spacex_shares": "2",          # SpaceX shares per child, Musk says
    "india_scheme": "11,000",      # Rs crore cabinet scheme
    "vietnam_tariff": "35%",       # US tariffs looming over Vietnam
    "batumi_minutes": "30",        # minutes the Batumi game was halted
    "gdp_growth": "4.3%",          # revised US GDP growth
    "paris_march": "2,000",        # marchers in Paris
    "mali_russians": "300",        # Russians killed backing Mali junta
    "futures_gain": "0.7%",        # S&P futures gain, Black Friday
}

# --- the day in UTC ----------------------------------------------------
TIMELINE = [
    ("00:00", "Gaza drone strike kills 3"),
    ("03:00", "Tanker capsizes off Ibiza"),
    ("06:00", "Black Friday opens: $12.9bn"),
    ("09:00", "S&P futures up 0.7%"),
    ("12:00", "EU debates $49bn loan"),
    ("18:00", "Wall St half-day ends 1pm ET"),
]

# --- the day in numbers -------------------------------------------------
NUMBERS_STRIP = [
    ("$12.9bn", "BLACK FRIDAY ONLINE SALES, ADOBE FORECAST"),
    ("$94.71", "BRENT CRUDE A BARREL, UP ON SUPPLY FEARS"),
    ("3.25%", "BANK OF KOREA RATE AFTER A 25BP HIKE"),
    ("$49bn", "EU LOAN FOR UKRAINE DEBATED IN BRUSSELS"),
]

# --- story records ------------------------------------------------------
# fields: n, region, kind (lead/picture/brief), headline, body, tag,
# source, icon (leads and pictures only)
STORIES = [
    # ---- 3 LEADS ------------------------------------------------------
    dict(n=1, region="MIDDLE EAST", kind="lead", icon="jet",
         headline="Drone strike kills 2 Italians in Kuwait",
         body=("Drones hit a Kuwaiti air-defence station, killing two "
               "Rheinmetall Italia technicians. Kuwait and Italy blame "
               "Iran; Tehran denies it."),
         tag="REPORTED", source="BBC / Reuters"),
    dict(n=2, region="MIDDLE EAST", kind="lead", icon="flame",
         headline="Israeli strikes kill 10 in Gaza",
         body=("Five strikes and a shooting killed 10 in Gaza, medics say, "
               "including Hamas official Khaled Abu Nada. Hamas will "
               "discuss a response."),
         tag="REPORTED", source="Reuters / AP"),
    dict(n=3, region="AMERICAS", kind="lead", icon="chart",
         headline="Black Friday: $12.9bn online sales forecast",
         body=("Adobe forecasts $12.9bn in US online sales today, up 9.2% "
               "on last year. Holiday sales pass $1tn; Wall St reopens "
               "half-day."),
         tag="FORECAST", source="Adobe / NRF"),
    # ---- 10 PICTURED --------------------------------------------------
    dict(n=4, region="EUROPE", kind="picture", icon="storm",
         headline="Zelenskyy warns of new mass strike on grid",
         body="Kyiv races to repair the grid as winter nears",
         tag="REPORTED", source="AP"),
    dict(n=5, region="MIDDLE EAST", kind="picture", icon="court",
         headline="Netanyahu trial: judges query key charges",
         body="PM says the case has 'collapsed' after queries",
         tag="REPORTED", source="BBC"),
    dict(n=6, region="MIDDLE EAST", kind="picture", icon="barrel",
         headline="Oil up as Iran claims mine strikes on ships",
         body="Brent $94.71, WTI $84.03 on supply fears",
         tag="REPORTED", source="Reuters"),
    dict(n=7, region="AMERICAS", kind="picture", icon="jet",
         headline="US clears $621.9m F-16 support for Ukraine",
         body="Paid for by European allies, State Dept says",
         tag="REPORTED", source="Reuters"),
    dict(n=8, region="EUROPE", kind="picture", icon="globe",
         headline="UK net migration lowest since 1997",
         body="Lowest since 1997 outside the pandemic years",
         tag="REPORTED", source="NYT"),
    dict(n=9, region="AMERICAS", kind="picture", icon="ball",
         headline="Steelers release Aaron Rodgers",
         body="Rudolph to start against Denver, reports say",
         tag="REPORTED", source="AP"),
    dict(n=10, region="ASIA", kind="picture", icon="crown",
         headline="Gukesh, Sindarov draw Game 3 of chess final",
         body="Nothing between them after three games",
         tag="REPORTED", source="India Today"),
    dict(n=11, region="EUROPE", kind="picture", icon="ship",
         headline="Tanker capsizes off Ibiza; 1 killed",
         body="Diesel tanker carried up to 7,000 tonnes",
         tag="REPORTED", source="BBC"),
    dict(n=12, region="ASIA", kind="picture", icon="rocket",
         headline="Kim vows 'uncontrollable' nuclear build-up",
         body="Accuses the US of heightening threats",
         tag="REPORTED", source="KCNA"),
    dict(n=13, region="EUROPE", kind="picture", icon="vote",
         headline="EU split over $49bn loan for Ukraine",
         body="Budget and loan talks drag on in Brussels",
         tag="REPORTED", source="AP"),
    # ---- 27 BRIEFS ----------------------------------------------------
    dict(n=14, region="ASIA", kind="brief",
         headline="Trump says he pressed Putin in China",
         tag="REPORTED", source="The Guardian"),
    dict(n=15, region="MIDDLE EAST", kind="brief",
         headline="Kushner urges Israel to drop 'permanent war mindset'",
         tag="REPORTED", source="AP"),
    dict(n=16, region="MIDDLE EAST", kind="brief",
         headline="Houthis, Saudis trade strikes across the Red Sea",
         tag="REPORTED", source="AP"),
    dict(n=17, region="EUROPE", kind="brief",
         headline="Russia hits 2 grain ships off Odesa",
         tag="REPORTED", source="Reuters"),
    dict(n=18, region="ASIA", kind="brief",
         headline="Bank of Korea lifts rate to 3.25% in 25bp hike",
         tag="REPORTED", source="Reuters"),
    dict(n=19, region="AMERICAS", kind="brief",
         headline="Brazil inflation eases to 0.22% in mid-November",
         tag="REPORTED", source="Reuters"),
    dict(n=20, region="AFRICA", kind="brief",
         headline="Guinea-Bissau delays elections to 2028",
         tag="REPORTED", source="Reuters"),
    dict(n=21, region="EUROPE", kind="brief",
         headline="Serbia sets presidential vote for 27 December",
         tag="REPORTED", source="Reuters"),
    dict(n=22, region="EUROPE", kind="brief",
         headline="Depardieu to stand trial over 2018 rape claim",
         tag="REPORTED", source="BBC"),
    dict(n=23, region="OCEANIA", kind="brief",
         headline="Sinner out of Australian Open 2027 with knee injury",
         tag="REPORTED", source="AP"),
    dict(n=24, region="AMERICAS", kind="brief",
         headline="Musk: every US child to get 2 SpaceX shares",
         tag="CLAIM", source="The Hindu"),
    dict(n=25, region="AFRICA", kind="brief",
         headline="Ramaphosa wins court bid over impeachment report",
         tag="REPORTED", source="AFP"),
    dict(n=26, region="ASIA", kind="brief",
         headline="Bangkok refinery fire hurts several, units shut",
         tag="REPORTED", source="Reuters"),
    dict(n=27, region="ASIA", kind="brief",
         headline="India approves Rs 11,000 crore factory scheme",
         tag="REPORTED", source="News On AIR"),
    dict(n=28, region="ASIA", kind="brief",
         headline="India court quashes Anand Mohan release",
         tag="REPORTED", source="Times of India"),
    dict(n=29, region="ASIA", kind="brief",
         headline="Vietnam seeks US trade deal as 35% tariffs loom",
         tag="REPORTED", source="Reuters"),
    dict(n=30, region="EUROPE", kind="brief",
         headline="BBC appeals Trump defamation case in Florida",
         tag="REPORTED", source="BBC"),
    dict(n=31, region="EUROPE", kind="brief",
         headline="Batumi game halted 30 minutes after fan clashes",
         tag="REPORTED", source="AP"),
    dict(n=32, region="OCEANIA", kind="brief",
         headline="Australia, Solomons sign pact to curb China sway",
         tag="REPORTED", source="AP"),
    dict(n=33, region="ASIA", kind="brief",
         headline="Bangladesh police tear-gas garment workers",
         tag="REPORTED", source="AP"),
    dict(n=34, region="AMERICAS", kind="brief",
         headline="Trump seeks probe into 'fake' GDP after 4.3% print",
         tag="CLAIM", source="Mint"),
    dict(n=35, region="EUROPE", kind="brief",
         headline="Estonia to shut rail border with Russia",
         tag="REPORTED", source="AP"),
    dict(n=36, region="EUROPE", kind="brief",
         headline="Britain shelters jets over drone threat",
         tag="REPORTED", source="BBC"),
    dict(n=37, region="EUROPE", kind="brief",
         headline="Paris march: 2,000 demand education funding",
         tag="REPORTED", source="AFP"),
    dict(n=38, region="AMERICAS", kind="brief",
         headline="Anthropic's Claude turns artifacts into apps",
         tag="REPORTED", source="Mashable"),
    dict(n=39, region="ASIA", kind="brief",
         headline="Singapore, CMA CGM trial cleaner ship fuel",
         tag="REPORTED", source="Reuters"),
    dict(n=40, region="AFRICA", kind="brief",
         headline="300+ Russians killed backing Mali's junta",
         tag="REPORTED", source="The Guardian"),
]

# --- map pins: (story number, longitude, latitude) ---------------------
MAP_PINS = [
    (1, 47.5, 29.3),    # Kuwait
    (2, 34.5, 31.5),    # Gaza
    (3, -74.0, 40.7),   # New York
    (4, 30.5, 50.4),    # Kyiv
    (11, 1.4, 38.9),    # Ibiza
    (12, 125.8, 39.0),  # Pyongyang
    (14, 116.4, 39.9),  # Beijing
    (20, -15.6, 11.9),  # Bissau
    (25, 28.2, -25.7),  # Pretoria
    (26, 100.5, 13.75),  # Bangkok
    (32, 160.0, -9.4),  # Honiara
    (40, -8.0, 12.6),   # Bamako
]

DATE_CHECK_LEFT_OUT = [
    "Cairo tanker fire (26 Nov)",
    "US tariff proposal (25 Nov)",
    "Anthropic IPO (last week)",
    "Thanksgiving storm, LaGuardia gusts (26 Nov)",
]
DATE_CHECK_NOT_YET = [
    "OPEC+ output decision (29 Nov)",
    "Cyber Monday sales (30 Nov)",
    "Serbia presidential vote (27 Dec)",
]

LEGEND_LINE = ("HOW SURE: REPORTED = as reported \u00b7 CLAIM = one side's "
               "claim, not verified \u00b7 FORECAST = a projection, not a "
               "result \u00b7 OFFICIALS = official statement")
SOURCES_LINE = ("Sources: BBC, Reuters, AP, AFP, CNN, NYT, Adobe, NRF, "
                "KCNA, IBGE, Bank of Korea \u2014 Friday 27 November 2026 "
                "(UTC)")


def validate():
    """Structural checks: 40 stories, 3/10/27 split, numbers 1-40 in
    order, every lead/picture has an icon, every map pin names a real
    story, every numbers-strip value traces to NUMBERS."""
    assert len(STORIES) == STORY_COUNT, len(STORIES)
    kinds = [s["kind"] for s in STORIES]
    assert kinds.count("lead") == 3, kinds.count("lead")
    assert kinds.count("picture") == 10, kinds.count("picture")
    assert kinds.count("brief") == 27, kinds.count("brief")
    assert [s["n"] for s in STORIES] == list(range(1, STORY_COUNT + 1))
    for s in STORIES:
        assert s["tag"] in ("REPORTED", "CLAIM", "FORECAST", "OFFICIALS",
                            "DENIAL", "ONGOING"), s
        assert s["source"], s
        if s["kind"] in ("lead", "picture"):
            assert s.get("icon"), s
    known = {s["n"] for s in STORIES}
    for n, _lon, _lat in MAP_PINS:
        assert n in known, n
    for value, _label in NUMBERS_STRIP:
        v = value.lstrip("$")
        if v.endswith("bn"):
            v = v[:-2]
        assert v in NUMBERS.values(), value
