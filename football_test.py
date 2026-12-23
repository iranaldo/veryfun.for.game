import json, urllib.request, urllib.error, datetime

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "Accept": "application/json, text/plain, */*"}
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y%m%d")

def fetch(name, url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read()
            print(f"{name}: HTTP {r.status} {len(body)} bytes")
            return body
    except urllib.error.HTTPError as e:
        print(f"{name}: HTTP {e.code} {len(e.read())} bytes")
    except Exception as e:
        print(f"{name}: ERROR {type(e).__name__} {e}")
    return None

# 1) Sofascore live events + statistics (corners) of first live match
body = fetch("Sofascore live", "https://www.sofascore.com/api/v1/sport/football/events/live")
if body:
    try:
        events = json.loads(body).get("events", [])
        print(f"  live matches: {len(events)}")
        for ev in events[:3]:
            print(f"  {ev['homeTeam']['name']} {ev['homeScore'].get('current','-')}-{ev['awayScore'].get('current','-')} {ev['awayTeam']['name']}")
        if events:
            eid = events[0]["id"]
            sb = fetch("Sofascore statistics", f"https://www.sofascore.com/api/v1/event/{eid}/statistics")
            if sb:
                txt = sb.decode("utf-8", "ignore").lower()
                print(f"  corners in statistics: {'corner' in txt}")
    except Exception as e:
        print(f"  parse error: {e}")

# 2) FotMob matches by date (unsigned; may be rejected)
for label, url in [("FotMob new", f"https://www.fotmob.com/api/data/matches?date={today}"),
                   ("FotMob old", f"https://www.fotmob.com/api/matches?date={today}")]:
    body = fetch(label, url)
    if body:
        try:
            data = json.loads(body)
            leagues = data.get("leagues", [])
            total = sum(len(l.get("matches", [])) for l in leagues)
            print(f"  leagues: {len(leagues)} matches: {total}")
        except Exception as e:
            print(f"  not JSON / parse error: {body[:120]!r}")

# 3) ESPN scoreboard (Premier League)
body = fetch("ESPN eng.1", "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard")
if body:
    try:
        evs = json.loads(body).get("events", [])
        print(f"  events: {len(evs)}")
        for ev in evs[:3]:
            print(f"  {ev.get('name')} | {ev.get('status',{}).get('type',{}).get('detail','')}")
    except Exception as e:
        print(f"  parse error: {e}")

# 4) LiveScore.com public API
body = fetch("LiveScore", f"https://prod-public-api.livescore.com/v1/api/app/date/soccer/{today}/0?MD=1")
if body:
    try:
        data = json.loads(body)
        stages = data.get("Stages", [])
        total = sum(len(s.get("Events", [])) for s in stages)
        print(f"  stages: {len(stages)} matches: {total}")
        txt = body.decode("utf-8", "ignore").lower()
        print(f"  corner field present: {'corner' in txt}")
    except Exception as e:
        print(f"  parse error: {e}")

# 5) Flashscore homepage reachability only
fetch("Flashscore home", "https://www.flashscore.com/")
print("DONE")
