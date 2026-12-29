"""
Configuration for the sports calendar generator.

Everything you might want to change lives in this file. generate.py reads it
and never needs editing for a new team or a new season.

HOW A SEASON ROLLS OVER
-----------------------
fixturedownload uses a slug per season, e.g. "epl-2026" for 2026/27.
When a new season starts, change the "slug" and "season" values here only.

TEAM NAMES
----------
"follow" holds the names EXACTLY as the data feed writes them (often short,
e.g. "Broncos"). "names" maps a feed name to the name shown in the calendar.
If a feed name is not in "names", the feed name is used as-is and the run
writes it to docs/diagnostics.txt so it can be corrected.
"""

# ---------------------------------------------------------------------------
# Sports: emoji, title format, and how long an event blocks out (minutes)
# ---------------------------------------------------------------------------
SPORTS = {
    "football":          {"emoji": "\u26bd\ufe0f", "format": "vs", "minutes": 120},
    "afl":               {"emoji": "\U0001f3c9", "format": "vs", "minutes": 165},
    "rugby_league":      {"emoji": "\U0001f3c9", "format": "vs", "minutes": 110},
    "rugby_union":       {"emoji": "\U0001f3c9", "format": "vs", "minutes": 120},
    "basketball_us":     {"emoji": "\U0001f3c0", "format": "@",  "minutes": 150},
    "basketball_au":     {"emoji": "\U0001f3c0", "format": "vs", "minutes": 120},
    "baseball":          {"emoji": "\u26be\ufe0f", "format": "@",  "minutes": 180},
    "ice_hockey":        {"emoji": "\U0001f3d2", "format": "@",  "minutes": 150},
    "american_football": {"emoji": "\U0001f3c8", "format": "@",  "minutes": 195},
    # "result": "winner" means this sport's feed never fills the score
    # columns, only the Winner column. fixturedownload has published six
    # finished Big Bash matches this season with a winner on five of them
    # and a score on none, because a T20 score is "8/185" and will not fit a
    # number. Without this, a cricket match sat on the unlock page waiting
    # for a score that was never coming, and the calendar never showed a
    # result at all.
    "cricket_t20":       {"emoji": "\U0001f3cf", "format": "vs", "minutes": 210,
                          "result": "winner"},
    "cricket_odi":       {"emoji": "\U0001f3cf", "format": "vs", "minutes": 480,
                          "result": "winner"},
    "cricket_test":      {"emoji": "\U0001f3cf", "format": "vs", "minutes": 420,
                          "result": "winner"},
    "f1":                {"emoji": "\U0001f3ce\ufe0f", "format": None, "minutes": None},
}

# ---------------------------------------------------------------------------
# Leagues fed by fixturedownload.com (free, no API key)
# ---------------------------------------------------------------------------
# gender:        "M" or "W". Appended in brackets after every team name.
# international: True means use country flags and Australian nicknames.
# follow:        feed team names to keep. Empty list = keep every match.
# competition:   line 1 of the calendar notes.
# stage:         line 2. "{round}" is replaced by the feed's round label.
# ---------------------------------------------------------------------------
LEAGUES = [
    # ---- Football, Chelsea -------------------------------------------------
    {"slug": "epl-2026", "sport": "football", "gender": "M",
     "follow": ["Chelsea"], "names": {"Bournemouth": "Bournemouth", "Brighton": "Brighton & Hove Albion",
               "Coventry": "Coventry City", "Hull": "Hull City",
               "Ipswich": "Ipswich Town", "Leeds": "Leeds United",
               "Man City": "Manchester City", "Man Utd": "Manchester United",
               "Newcastle": "Newcastle United",
               "Nott'm Forest": "Nottingham Forest",
               "Spurs": "Tottenham Hotspur"},
     "competition": "Premier League", "stage": "2026/27 Regular Season, {round}"},

    {"slug": "wsl-2026", "sport": "football", "gender": "W",
     "follow": ["Chelsea"], "names": {},
     "competition": "Women's Super League", "stage": "2026/27 Regular Season, {round}"},

    {"slug": "champions-league-2026", "sport": "football", "gender": "M",
     "follow": ["Chelsea"], "names": {"Atleti": "Atletico Madrid", "B. Dortmund": "Borussia Dortmund",
               "Bayern M\u00fcnchen": "Bayern Munich", "Inter": "Inter Milan",
               "Leipzig": "RB Leipzig", "Man City": "Manchester City",
               "Man Utd": "Manchester United", "PSV": "PSV Eindhoven",
               "Paris": "Paris Saint-Germain", "S. Bratislava": "Slovan Bratislava",
               "Shakhtar": "Shakhtar Donetsk", "Slavia Praha": "Slavia Prague",
               "Sporting CP": "Sporting Lisbon"},
     "competition": "UEFA Champions League", "stage": "2026/27 Season, {round}"},

    {"slug": "europa-league-2026", "sport": "football", "gender": "M",
     "follow": ["Chelsea"], "names": {},
     "competition": "UEFA Europa League", "stage": "2026/27 Season, {round}"},

    {"slug": "conference-league-2026", "sport": "football", "gender": "M",
     "follow": ["Chelsea"], "names": {},
     "competition": "UEFA Conference League", "stage": "2026/27 Season, {round}"},

    # ---- Football, Perth Glory --------------------------------------------
    {"slug": "aleague-men-2026", "sport": "football", "gender": "M",
     "follow": ["Perth Glory", "Perth"], "names": {"Auckland": "Auckland FC", "Macarthur": "Macarthur FC",
               "Sydney": "Sydney FC", "Perth": "Perth Glory"},
     "competition": "A-League Men", "stage": "2026/27 Regular Season, {round}"},

    {"slug": "aleague-women-2026", "sport": "football", "gender": "W",
     "follow": ["Perth Glory", "Perth"],
     "names": {"Perth": "Perth Glory", "Sydney": "Sydney FC",
               "Macarthur": "Macarthur FC", "Auckland": "Auckland FC"},
     "competition": "A-League Women", "stage": "2026/27 Regular Season, {round}"},

    {"slug": "australia-cup-2026", "knockout": True, "sport": "football", "gender": "M",
     "follow": ["Perth Glory", "Perth"], "names": {"Perth": "Perth Glory"},
     "competition": "Australia Cup", "stage": "2026 {round}"},

    # ---- Australian rules, Essendon ---------------------------------------
    {"slug": "afl-2027", "sport": "afl", "gender": "M",
     "follow": ["Essendon"], "names": {"GWS GIANTS": "GWS Giants", "Gold Coast SUNS": "Gold Coast Suns"},
     "competition": "Australian Football League", "stage": "2027 Season, {round}"},

    {"slug": "aflw-2026", "sport": "afl", "gender": "W",
     "follow": ["Essendon"], "names": {"GWS GIANTS": "GWS Giants", "Gold Coast SUNS": "Gold Coast Suns"},
     "competition": "AFL Women's", "stage": "2026 Season, {round}"},

    # ---- Rugby league, Brisbane Broncos -----------------------------------
    {"slug": "nrl-2027", "sport": "rugby_league", "gender": "M",
     "follow": ["Broncos"], "names": {"Broncos": "Brisbane Broncos",
               "Bulldogs": "Canterbury-Bankstown Bulldogs",
               "Cowboys": "North Queensland Cowboys", "Dolphins": "Dolphins",
               "Dragons": "St George Illawarra Dragons",
               "Eels": "Parramatta Eels", "Knights": "Newcastle Knights",
               "Panthers": "Penrith Panthers",
               "Rabbitohs": "South Sydney Rabbitohs", "Raiders": "Canberra Raiders",
               "Roosters": "Sydney Roosters",
               "Sea Eagles": "Manly Warringah Sea Eagles",
               "Sharks": "Cronulla-Sutherland Sharks", "Storm": "Melbourne Storm",
               "Titans": "Gold Coast Titans", "Warriors": "New Zealand Warriors"},
     "competition": "National Rugby League", "stage": "2027 Season, {round}"},

    {"slug": "nrlw-2026", "sport": "rugby_league", "gender": "W",
     "follow": ["Broncos"], "names": {"Broncos": "Brisbane Broncos",
               "Bulldogs": "Canterbury-Bankstown Bulldogs",
               "Cowboys": "North Queensland Cowboys", "Dolphins": "Dolphins",
               "Dragons": "St George Illawarra Dragons",
               "Eels": "Parramatta Eels", "Knights": "Newcastle Knights",
               "Panthers": "Penrith Panthers",
               "Rabbitohs": "South Sydney Rabbitohs", "Raiders": "Canberra Raiders",
               "Roosters": "Sydney Roosters",
               "Sea Eagles": "Manly Warringah Sea Eagles",
               "Sharks": "Cronulla-Sutherland Sharks", "Storm": "Melbourne Storm",
               "Titans": "Gold Coast Titans", "Warriors": "New Zealand Warriors"},
     "competition": "NRL Women's Premiership", "stage": "2026 Season, {round}"},

    # ---- Rugby union, Western Force ---------------------------------------
    {"slug": "super-rugby-pacific-2027", "sport": "rugby_union", "gender": "M",
     "follow": ["Western Force", "Force"], "names": {"Force": "Western Force"},
     "competition": "Super Rugby Pacific", "stage": "2027 Season, {round}"},

    # ---- Basketball --------------------------------------------------------
    {"slug": "nbl-2026", "sport": "basketball_au", "gender": "M",
     "follow": ["Perth Wildcats", "Perth"], "names": {"Perth": "Perth Wildcats"},
     "competition": "National Basketball League", "stage": "2026/27 Season, {round}"},

    {"slug": "wnbl-2026", "sport": "basketball_au", "gender": "W",
     "follow": ["Perth Lynx", "Perth"], "names": {"Perth": "Perth Lynx"},
     "competition": "Women's National Basketball League",
     "stage": "2026/27 Season, {round}"},

    # ---- Baseball, ice hockey, American football --------------------------
    {"slug": "mlb-2027", "sport": "baseball", "gender": "M",
     "follow": ["Colorado Rockies"], "names": {},
     "competition": "Major League Baseball", "stage": "2027 Regular Season"},

    {"slug": "nfl-2026", "sport": "american_football", "gender": "M",
     "follow": ["Denver Broncos"], "names": {},
     "competition": "National Football League", "stage": "2026 Season, {round}"},

    # ---- Cricket, Perth Scorchers -----------------------------------------
    {"slug": "bbl-2026", "sport": "cricket_t20", "gender": "M",
     "follow": ["Perth Scorchers", "Scorchers"],
     "names": {"Scorchers": "Perth Scorchers"},
     "competition": "Big Bash League", "stage": "2026/27 Season, {round}"},

    {"slug": "wbbl-2026", "sport": "cricket_t20", "gender": "W",
     "follow": ["Perth Scorchers", "Scorchers"],
     "names": {"Scorchers": "Perth Scorchers"},
     "competition": "Women's Big Bash League", "stage": "2026 Season, {round}"},

    # ---- Australian national teams, tournaments only -----------------------
    {"slug": "rugby-league-world-cup-2026", "knockout": True, "sport": "rugby_league", "gender": "M",
     "international": True, "follow": ["Australia"], "names": {"IR Iran": "Iran", "Korea Republic": "South Korea",
               "USA": "United States", "Congo DR": "DR Congo",
               "T\u00fcrkiye": "Turkey", "Tonga XIII": "Tonga"},
     "competition": "Rugby League World Cup 2026", "stage": "{round}"},

    {"slug": "fifa-world-cup-2026", "knockout": True, "sport": "football", "gender": "M",
     "international": True, "follow": ["Australia"], "names": {"IR Iran": "Iran", "Korea Republic": "South Korea",
               "USA": "United States", "Congo DR": "DR Congo",
               "T\u00fcrkiye": "Turkey", "Tonga XIII": "Tonga"},
     "competition": "FIFA World Cup 2026", "stage": "{round}"},

    {"slug": "mens-t20-world-cup-2026", "knockout": True, "sport": "cricket_t20", "gender": "M",
     "international": True, "follow": ["Australia"], "names": {"IR Iran": "Iran", "Korea Republic": "South Korea",
               "USA": "United States", "Congo DR": "DR Congo",
               "T\u00fcrkiye": "Turkey", "Tonga XIII": "Tonga"},
     "competition": "ICC Men's T20 World Cup 2026", "stage": "{round}"},

    {"slug": "rugby-world-cup-2027", "knockout": True, "sport": "rugby_union",
     "gender": "M", "international": True, "follow": ["Australia"],
     "names": {"USA": "United States", "Hong Kong China": "Hong Kong"},
     "competition": "Rugby World Cup 2027", "stage": "{round}"},
]

# ---------------------------------------------------------------------------
# Formula 1 (Jolpica API, free, no key)
# ---------------------------------------------------------------------------
F1_SEASON = 2026
F1_COMPETITION = "2026 Formula 1 World Championship"
F1_INCLUDE_PRACTICE = True

# Session key in the API -> (title text, minutes)
F1_SESSIONS = {
    "FirstPractice":  ("Practice 1", 60),
    "SecondPractice": ("Practice 2", 60),
    "ThirdPractice":  ("Practice 3", 60),
    "SprintQualifying": ("Sprint Qualifying", 45),
    "SprintShootout": ("Sprint Qualifying", 45),
    "Sprint":         ("Sprint", 30),
    "Qualifying":     ("Qualifying", 60),
    "Race":           ("Grand Prix", 120),
}

# ---------------------------------------------------------------------------
# International teams: flags and Australian nicknames
# ---------------------------------------------------------------------------
AUS_NICKNAMES = {
    ("football", "M"): "Socceroos",
    ("football", "W"): "Matildas",
    ("rugby_union", "M"): "Wallabies",
    ("rugby_union", "W"): "Wallaroos",
    ("rugby_league", "M"): "Kangaroos",
    ("rugby_league", "W"): "Jillaroos",
    ("basketball_us", "M"): "Boomers",
    ("basketball_us", "W"): "Opals",
    ("basketball_au", "M"): "Boomers",
    ("basketball_au", "W"): "Opals",
    # Cricket has no nickname, so it falls back to (M) / (W).
}

COUNTRY_FLAGS = {
    "Malawi": "\U0001f1f2\U0001f1fc",
    "Australia": "\U0001f1e6\U0001f1fa", "China": "\U0001f1e8\U0001f1f3",
    "Japan": "\U0001f1ef\U0001f1f5", "South Korea": "\U0001f1f0\U0001f1f7",
    "New Zealand": "\U0001f1f3\U0001f1ff", "England": "\U0001f3f4\U000e0067\U000e0062\U000e0065\U000e006e\U000e0067\U000e007f",
    "Scotland": "\U0001f3f4\U000e0067\U000e0062\U000e0073\U000e0063\U000e0074\U000e007f",
    "Wales": "\U0001f3f4\U000e0067\U000e0062\U000e0077\U000e006c\U000e0073\U000e007f",
    "Ireland": "\U0001f1ee\U0001f1ea", "France": "\U0001f1eb\U0001f1f7",
    "Italy": "\U0001f1ee\U0001f1f9", "Spain": "\U0001f1ea\U0001f1f8",
    "Germany": "\U0001f1e9\U0001f1ea", "Portugal": "\U0001f1f5\U0001f1f9",
    "Netherlands": "\U0001f1f3\U0001f1f1", "Belgium": "\U0001f1e7\U0001f1ea",
    "Argentina": "\U0001f1e6\U0001f1f7", "Brazil": "\U0001f1e7\U0001f1f7",
    "United States": "\U0001f1fa\U0001f1f8", "USA": "\U0001f1fa\U0001f1f8",
    "Canada": "\U0001f1e8\U0001f1e6", "Mexico": "\U0001f1f2\U0001f1fd",
    "India": "\U0001f1ee\U0001f1f3", "Pakistan": "\U0001f1f5\U0001f1f0",
    "South Africa": "\U0001f1ff\U0001f1e6", "Sri Lanka": "\U0001f1f1\U0001f1f0",
    "Bangladesh": "\U0001f1e7\U0001f1e9", "Afghanistan": "\U0001f1e6\U0001f1eb",
    "West Indies": "\U0001f3f4", "Zimbabwe": "\U0001f1ff\U0001f1fc",
    "Fiji": "\U0001f1eb\U0001f1ef", "Samoa": "\U0001f1fc\U0001f1f8",
    "Tonga": "\U0001f1f9\U0001f1f4", "Papua New Guinea": "\U0001f1f5\U0001f1ec",
    "Georgia": "\U0001f1ec\U0001f1ea", "Romania": "\U0001f1f7\U0001f1f4",
    "Hong Kong": "\U0001f1ed\U0001f1f0",
    "Saudi Arabia": "\U0001f1f8\U0001f1e6", "Qatar": "\U0001f1f6\U0001f1e6",
    "Iran": "\U0001f1ee\U0001f1f7", "Iraq": "\U0001f1ee\U0001f1f6",
    "Vietnam": "\U0001f1fb\U0001f1f3", "Thailand": "\U0001f1f9\U0001f1ed",
    "Philippines": "\U0001f1f5\U0001f1ed", "Indonesia": "\U0001f1ee\U0001f1e9",
    "Uzbekistan": "\U0001f1fa\U0001f1ff", "Jordan": "\U0001f1ef\U0001f1f4",
    "Chinese Taipei": "\U0001f1f9\U0001f1fc", "North Korea": "\U0001f1f0\U0001f1f5",
    "Norway": "\U0001f1f3\U0001f1f4", "Sweden": "\U0001f1f8\U0001f1ea",
    "Denmark": "\U0001f1e9\U0001f1f0", "Switzerland": "\U0001f1e8\U0001f1ed",
    "Croatia": "\U0001f1ed\U0001f1f7", "Poland": "\U0001f1f5\U0001f1f1",
    "Morocco": "\U0001f1f2\U0001f1e6", "Senegal": "\U0001f1f8\U0001f1f3",
    "Nigeria": "\U0001f1f3\U0001f1ec", "Ghana": "\U0001f1ec\U0001f1ed",
    "Egypt": "\U0001f1ea\U0001f1ec", "Uruguay": "\U0001f1fa\U0001f1fe",
    "Colombia": "\U0001f1e8\U0001f1f4", "Chile": "\U0001f1e8\U0001f1f1",
    "Singapore": "\U0001f1f8\U0001f1ec", "Tajikistan": "\U0001f1f9\U0001f1ef",
    "Cook Islands": "\U0001f1e8\U0001f1f0", "Turkey": "\U0001f1f9\U0001f1f7",
    "Paraguay": "\U0001f1f5\U0001f1fe", "Oman": "\U0001f1f4\U0001f1f2",
    "Lebanon": "\U0001f1f1\U0001f1e7", "DR Congo": "\U0001f1e8\U0001f1e9",
    "Czechia": "\U0001f1e8\U0001f1ff", "Austria": "\U0001f1e6\U0001f1f9",
    "Algeria": "\U0001f1e9\U0001f1ff", "Tunisia": "\U0001f1f9\U0001f1f3",
    "Ecuador": "\U0001f1ea\U0001f1e8", "Panama": "\U0001f1f5\U0001f1e6",
    "Haiti": "\U0001f1ed\U0001f1f9", "Cura\u00e7ao": "\U0001f1e8\U0001f1fc",
    "Cabo Verde": "\U0001f1e8\U0001f1fb", "C\u00f4te d'Ivoire": "\U0001f1e8\U0001f1ee",
    "Bosnia and Herzegovina": "\U0001f1e7\U0001f1e6",
    "Namibia": "\U0001f1f3\U0001f1e6", "Nepal": "\U0001f1f3\U0001f1f5",
    "United Arab Emirates": "\U0001f1e6\U0001f1ea",
}


# ---------------------------------------------------------------------------
# Extra time markers appended to the event title after the scores
# ---------------------------------------------------------------------------
# NOTE: the fixture feed does not say whether a match went to extra time, so
# nothing uses this yet. It is wired up ready for a phase two results source.
EXTRA_TIME = {
    "football":          {"aet": "a.e.t"},
    "rugby_union":       {"aet": "a.e.t"},
    "afl":               {"aet": "a.e.t"},
    "rugby_league":      {"gp": "GP"},
    "basketball_us":     {"ot": "OT", "2ot": "2OT", "3ot": "3OT", "4ot": "4OT"},
    "basketball_au":     {"ot": "OT", "2ot": "2OT", "3ot": "3OT", "4ot": "4OT"},
    "ice_hockey":        {"ot": "OT", "so": "SO"},
    "american_football": {"ot": "OT", "2ot": "2OT"},
    "baseball":          {},   # written as F/10, F/11 from the innings count
    "cricket_t20":       {"so": "S/O"},
    "cricket_odi":       {"so": "S/O"},
    "cricket_test":      {},
}



# ---------------------------------------------------------------------------
# Official league feeds (free, no key) that carry preseason and playoffs
# ---------------------------------------------------------------------------
# fixturedownload publishes regular season and finals only, so the NBA and NHL
# come straight from the leagues instead. If one of these ever fails, the
# generator falls back to the fixturedownload slug named in "fallback".
OFFICIAL_SOURCES = [
    {"source": "nhl", "sport": "ice_hockey", "gender": "M",
     "team": "Colorado Avalanche", "team_code": "COL", "season": "20262027",
     "competition": "National Hockey League",
     "fallback": {"slug": "nhl-2026", "follow": ["Colorado Avalanche"],
                  "stage": "2026/27 Regular Season"}},
]

# ---------------------------------------------------------------------------
# Past seasons
# ---------------------------------------------------------------------------
# How many finished seasons to keep behind each competition above, so a game
# from years ago can still be found in the calendar under the date it was
# played. These are never spoilers: their scores always show and they never
# appear on the unlock page.
#
# The slugs are worked out from the live ones, so this is the only number to
# change. Set it to 0 to switch the archive off entirely.
HISTORY_YEARS = 5

# Competitions Sean only wants history for. The live fixtures for these come
# from an ICS feed or an official API above, so the fixturedownload slug named
# here is never loaded itself, only the seasons behind it.
HISTORY_EXTRA = [
    {"slug": "nba-2026", "sport": "basketball_us", "gender": "M",
     "follow": ["Denver Nuggets"], "names": {},
     "competition": "NBA", "stage": "2026/27 Regular Season"},

    {"slug": "nhl-2026", "sport": "ice_hockey", "gender": "M",
     "follow": ["Colorado Avalanche"], "names": {},
     "competition": "National Hockey League",
     "stage": "2026/27 Regular Season"},

    # Seeds only.  These slugs are never fetched: history_leagues() reads
    # the stem to derive the finished seasons underneath them.  When
    # fixturedownload publishes one of these seasons, move it to LEAGUES.
    {"slug": "nations-championship-2027", "sport": "rugby_union",
     "gender": "M", "international": True, "follow": ["Australia"],
     "names": {},
     "competition": "Rugby Nations Championship",
     "stage": "2027 Season, {round}"},

    {"slug": "womens-rugby-world-cup-2026", "sport": "rugby_union",
     "gender": "W", "international": True, "follow": ["Australia"],
     "names": {"USA": "United States"},
     "competition": "Women's Rugby World Cup", "stage": "2026, {round}"},

    # Club and country mixed, so gender markers rather than flags.
    {"slug": "british-and-irish-lions-2026", "sport": "rugby_union",
     "gender": "M", "follow": ["Wallabies", "Western Force"], "names": {},
     "competition": "British & Irish Lions Tour", "stage": "2026, {round}"},
]

# ---------------------------------------------------------------------------
# Real cricket scores, from ESPN
# ---------------------------------------------------------------------------
# fixturedownload gives cricket a winner and no numbers, because a T20 score
# is "185/4" and will not fit a plain score column. ESPN publishes the real
# innings scores on a free, keyless endpoint, the same sort of public API the
# NHL fixtures already come from.
#
# fixturedownload stays the schedule, because every match UID is built from
# its slug and match number, and changing those would re-hide every score
# Sean has already unlocked. ESPN is consulted only for the numbers, matched
# on the date and both team names, exactly as Jolpica and OpenF1 are paired
# for Formula 1.
#
# Nothing is cached. A season is a handful of matches for one team, the
# endpoint takes one date at a time and answers in a moment, and this project
# has already been bitten twice by state that round-trips through Pages. A
# build that re-derives every score from the source cannot serve a stale one.
#
# Map a live slug to its ESPN league id. Past seasons are deliberately left
# out: their scores would cost a lookup each and they are never going to
# change. Find an id by opening
# https://site.api.espn.com/apis/site/v2/sports/cricket/<id>/scoreboard
# and seeing which competition answers.
CRICKET_SCORE_LEAGUES = {
    "bbl-2026": 8044,
}

# The most date lookups one build may make, across every sport, so a
# misconfiguration costs a slow build rather than a few hundred requests to
# someone else's server.
# Each lookup is one date for one competition, remembered for the rest of
# the build. A date whose teams do not match costs two more, because the
# neighbouring days are tried for the timezone difference. The diagnostics
# report how many were actually sent, which is the number to watch: if it
# climbs into the hundreds every build, these results want caching rather
# than re-fetching.
ESPN_SCORE_LOOKUPS = 150

# How long after a match starts before ESPN not having it is worth writing
# down. Below this it is probably still being played.
ESPN_SETTLE_HOURS = 6

# ---------------------------------------------------------------------------
# Feeds that shrink on purpose
# ---------------------------------------------------------------------------
# Named by their key in feed_counts.json. These publish a rolling window
# rather than a whole season, so they lose fixtures steadily as games are
# played and will never again reach the count they opened with. The shrink
# guard measures them against the previous build instead of their best ever,
# so a normal week passes in silence while a sudden collapse still warns.
#
# The NBA calendar went from 82 fixtures to 61 between October and Christmas
# 2026 simply by the season happening, which crossed the guard's threshold
# and would have put an amber banner on the unlock page every night until
# April. Add a feed here when it earns a warning for no reason twice.
DRAINING_FEEDS = [
    "ics:NBA",
]

# Stage wording per game type
NBA_STAGES = {"1": "2026/27 Preseason", "2": "2026/27 Regular Season",
              "3": "2027 All-Star", "4": "2027 Playoffs", "5": "2027 Play-In"}
NHL_STAGES = {1: "2026/27 Preseason", 2: "2026/27 Regular Season",
              3: "2027 Stanley Cup Playoffs"}


# ---------------------------------------------------------------------------
# Published team calendars (.ics feeds), free and keyless
# ---------------------------------------------------------------------------
# Used only for competitions the main feeds do not carry, such as the FA Cup,
# the League Cup and the Women's Champions League. "only_tags" is what keeps
# these from duplicating fixtures we already get elsewhere: a fixture is kept
# only if its tag is listed here.
#
# fixtur.es writes titles as "Home - Away [TAG] (1-2)".
# Set "only_tags": None to take every fixture in the feed.
# ---------------------------------------------------------------------------
# HOW LINE 2 OF THE NOTES IS WORKED OUT FOR AN .ics FEED
# ---------------------------------------------------------------------------
# fixturedownload leagues above get line 2 from their own "stage" setting,
# because that feed carries a round number. The .ics feeds do not, so each one
# gets a "stage_from" list instead: rules tried in order, first one that
# produces text wins. The rules are:
#
#   "description 1"      the first line of the feed's own DESCRIPTION
#   "description 2"      the second line of it
#   "categories"         the feed's CATEGORIES property
#   {"windows": "name"}  look the date up in ICS_STAGE_WINDOWS below
#   {"fixed": "text"}    always this text
#
# Whatever comes back is trimmed at the first "|" (change with "stage_cut"),
# because several feeds put the stage first and then a broadcast plug after a
# pipe. Text starting with anything in ICS_STAGE_IGNORE is thrown away, which
# is how a feed with no stage at all avoids putting "Watch the game on CBS"
# in the notes. A feed with no "stage_from" at all keeps the old behaviour of
# one line of notes.
# ---------------------------------------------------------------------------

# Rubbish that some feeds put in DESCRIPTION. Matched on the start of the
# line, case-insensitive.
ICS_STAGE_IGNORE = [
    "watch ", "watch the game", "download ", "support fixtur",
    "calendar not up to date", "http", "▶", "⚠", "join in",
    "get tickets", "buy tickets", "tickets",
    # A VALARM inside the event carries its own DESCRIPTION, almost always
    # just "Reminder". The parser skips nested blocks now, so these should
    # never be reached, but a stage line reading "Reminder" is the exact
    # thing that went wrong on 8 October, so it is blocked here as well.
    "reminder", "alarm", "alert", "notification",
]

# Named sets of month-day windows for feeds that carry no stage of their own.
# Only the month and day are used, so these keep working every year without
# being edited. A window whose "from" is later than its "to" wraps over new
# year. A date in no window gets no line 2 rather than a wrong one.
ICS_STAGE_WINDOWS = {
    # NFL: preseason through August, regular season to early January, then
    # the playoffs. The Broncos' own feed carries no stage at all.
    "nfl": [
        {"from": "07-15", "to": "08-31", "stage": "Preseason"},
        {"from": "09-01", "to": "01-07", "stage": "Regular Season"},
        {"from": "01-08", "to": "02-20", "stage": "Postseason"},
    ],
}

ICS_SOURCES = [
    # Chelsea men: cups only, everything else comes from fixturedownload.
    # This feed carries no stage or round, so line 2 names the stage of the
    # season instead of leaving the notes as a single line.
    {"name": "Chelsea men", "url": "https://ics.fixtur.es/v2/chelsea.ics",
     "sport": "football", "gender": "M", "team": "Chelsea",
     "knockout": True, "only_tags": ["FA", "LC"],
     "tag_names": {"FA": "FA Cup", "LC": "EFL Cup"},
     "stage_from": [{"fixed": "2026/27 Season"}]},

    # Chelsea women: this feed tags the competition, so no guessing.
    {"name": "Chelsea women", "url": "https://ics.fixtur.es/v2/chelsea-women.ics",
     "sport": "football", "gender": "W", "team": "Chelsea",
     "knockout": True, "only_tags": ["CL", "FA", "LC"],
     "tag_names": {"CL": "UEFA Women's Champions League",
                   "FA": "Women's FA Cup", "LC": "Women's League Cup"},
     "stage_from": [{"fixed": "2026/27 Season"}]},

    # Socceroos. This feed puts the match URL on line 1 and the competition
    # on line 2, e.g. "Friendlies", "World Cup Grp. D", "Asian Cup Grp. D".
    {"name": "Socceroos",
     "url": "https://pub.fotmob.com/prod/pub/api/v2/calendar/team/6716.ics",
     "sport": "football", "gender": "M", "team": "Australia",
     "international": True, "only_tags": None,
     "competition": "Australia International",
     "stage_from": ["description 2"],
     "strip_suffix": [" starting in 15 minutes"]},

    # Matildas. Line 1 is the competition, then a pipe and a broadcast plug,
    # e.g. "International Friendlies (Women) | Watch live on Paramount +".
    {"name": "Football Australia",
     "url": "https://ics.ecal.com/ecal-sub/69219a2b0a1af200082b4a47/Football%20Australia.ics",
     "sport": "football", "gender": "W", "team": "Australia",
     "international": True, "only_tags": None,
     "competition": "Australia International",
     "stage_from": ["description 1"],
     # This feed carries more than fixtures. As well as ticket alerts it
     # publishes YouTube highlights entries, whose titles carry the score in
     # plain text ("Germany Women 4 - Australia Women 4"), so the parser reads
     # the 4 as part of the team name and the event is a spoiler as well as
     # clutter. Both markers are listed because either alone would be one
     # feed change away from letting them back in.
     "skip_if_contains": ["Ticket Alert", "\U0001f3ab",
                          "Match Highlights", "▶"],
     "names": {"Matildas": "Australia", "Australia Women": "Australia",
               "Colombia Women": "Colombia", "Germany Women": "Germany",
               "Haiti Women": "Haiti", "England Women": "England",
               "Japan Women": "Japan", "China PR Women": "China",
               "New Zealand Women": "New Zealand", "USA Women": "United States"}},

    # Denver Broncos: this one carries preseason fixtures, which
    # fixturedownload does not, but its DESCRIPTION is only a broadcast plug,
    # so the stage has to come from the date.
    {"name": "Denver Broncos",
     "url": "https://www.denverbroncos.com/api/addToCalendar/ag/s?text=",
     "sport": "american_football", "gender": "M", "team": "Denver Broncos",
     "only_tags": None, "away_first": True,
     "competition": "National Football League",
     "stage_from": ["description 1", {"windows": "nfl"}]},

    # NBA: replaces the league's own feed, which blocks GitHub. Carries
    # preseason and venues. Line 1 of DESCRIPTION is the stage, e.g.
    # "Preseason", "NBA Regular Season", "Emirates NBA Cup, West Group A".
    {"name": "NBA",
     "url": "https://ics.ecal.com/ecal-sub/68e381838a5ca700082bcb5c/NBA.ics",
     "sport": "basketball_us", "gender": "M", "team": "Denver Nuggets",
     "only_tags": None, "away_first": True,
     # This feed publishes fixtures and never a score, so the numbers come
     # from ESPN's free, keyless scoreboard, matched on the date and both
     # team names. The feed stays the schedule, so no UID changes and
     # nothing already unlocked is re-hidden.
     "espn": "basketball/nba",
     "competition": "National Basketball Association",
     "stage_from": ["description 1"],
     # The feed repeats "NBA" in the stage, which line 1 of the notes has
     # already said. Each pair is a plain find and replace, applied in order.
     "stage_replace": [["NBA Regular Season", "Regular Season"],
                       ["Emirates NBA Cup", "NBA Cup"],
                       ["Regular Season AWS NBA ", "Regular Season, "],
                       ["Regular Season NBA ", "Regular Season, "]]},
]

# Ignore anything in those feeds before this date, otherwise a decade of old
# fixtures lands in the calendar.
ICS_EARLIEST = "2026-07-01"

# ---------------------------------------------------------------------------
# Hand-entered fixtures
# ---------------------------------------------------------------------------
# For competitions with no free data feed: FA Cup, EFL Cup (League Cup), the
# Women's Champions League, and anything else that has to be typed in.
#
# "start" is in UTC, written as "YYYY-MM-DD HH:MM". To convert from Perth
# time, subtract 8 hours. From UK summer time, subtract 1 hour.
# Set "international": True to get country flags instead of (M) / (W).
#
# Add a line by copying an existing one. A trailing comma on every line is
# required, and the indentation must match.
MANUAL_FIXTURES = [
    # Empty on purpose. Example of the shape, copy and uncomment to use:
    # {"sport": "football", "gender": "M",
    #  "home": "Chelsea", "away": "Leeds United",
    #  "start": "2026-09-09 18:45", "location": "Stamford Bridge",
    #  "competition": "EFL Cup", "stage": "2026/27 Third Round"},
]

# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
CALENDAR_NAME = "Sport"
OUTPUT_DIR = "docs"
OUTPUT_FILE = "calendar.ics"

# A feed that times out does not raise an error, it just returns nothing, so
# the build will happily publish a calendar with a whole league missing from
# it. Every run publishes docs/feed_counts.json next to the calendar, holding
# each feed's count and its best ever, and the next run reads it back and
# compares feed by feed.
#
# A feed below MIN_FEED_FRACTION of its best raises a build warning, which
# reaches the 9pm notification and the unlock page like any other failed
# check. It does NOT block the publish. Blocking was tried from 8 to 12
# October and locked itself on: a refusal publishes nothing, so the counts it
# compares against never moved, so every later run refused for the same
# reason and the calendar went stale for two days.
#
# Both tests must fail before it says anything, because the fraction alone
# cries wolf on a small feed: a knockout competition withholding one of three
# fixtures is a 33% drop and entirely normal. MIN_FEED_DROP is the smallest
# number of lost fixtures worth mentioning. Set MIN_FEED_FRACTION to 0 to
# turn the whole thing off.
#
# When a drop is real, because a season slug was rolled over here, run the
# workflow by hand from the Actions tab with allow_shrink ticked. That resets
# every feed's best ever to today's count and silences the warning.
MIN_FEED_FRACTION = 0.75
MIN_FEED_DROP = 3
PUBLISHED_COUNTS_URL = ("https://2dwb9p9kdj-ship-it.github.io/"
                        "sports-calendar/feed_counts.json")

# Scores are never shown until you have unlocked the match. Setting this to
# False hides every score regardless, which is the phase 1 behaviour.
INCLUDE_SCORES = True

# The list of matches you have told the unlock page you have already seen.
WATCHED_FILE = "watched.json"

# How many finished-but-locked matches to publish for the unlock page.
PENDING_LIMIT = 200

# Period-by-period scores for ice hockey. Each one costs a separate request,
# so only unlocked games are fetched and the number is capped per build.
NHL_PERIOD_SCORES = True
NHL_PERIOD_LIMIT = 120

# How many match names to list in the daily reminder.
NOTIFY_LIMIT = 8
