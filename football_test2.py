import json, urllib.request, urllib.error, datetime

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "Accept": "application/json, text/plain, */*"}
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y%m%d")

def fetch(name, url):
    req = urllib.request.Request(url, headers=UA)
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

# 1) ESPN all leagues + summary statistics (corners?) for first event
body = fetch("ESPN all", "https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard?limit=200")
eid = None
if body:
    try:
        evs = json.loads(body).get("events", [])
        print(f"  events: {len(evs)}")
        for ev in evs[:5]:
            print(f"  {ev.get('name')} | {ev.get('status',{}).get('type',{}).get('detail','')}")
        if evs:
            eid = evs[0]["id"]
    except Exception as e:
        print(f"  parse error: {e}")
if eid:
    sb = fetch("ESPN summary", f"https://site.api.espn.com/apis/site/v2/sports/soccer/all/summary?event={eid}")
    if sb:
        txt = sb.decode("utf-8", "ignore").lower()
        print(f"  corner in summary: {'corner' in txt}")
        try:
            data = json.loads(sb)
            for team in data.get("boxscore", {}).get("teams", []):
                stats = {s.get("name"): s.get("displayValue") for s in team.get("statistics", [])}
                print(f"  {team.get('team',{}).get('displayName')}: {stats}")
        except Exception as e:
            print(f"  summary parse error: {e}")

# 2) Sofascore api subdomain
fetch("Sofascore api subdomain", "https://api.sofascore.com/api/v1/sport/football/events/live")

# 3) LiveScore match detail endpoints using a real event id
body = fetch("LiveScore list", f"https://prod-public-api.livescore.com/v1/api/app/date/soccer/{today}/0?MD=1")
event_id = None
if body:
    try:
        for stage in json.loads(body).get("Stages", []):
            for ev in stage.get("Events", []):
                if ev.get("Eps") not in (None, "NS"):
                    event_id = ev.get("Eid")
                    break
            if event_id:
                break
        print(f"  sample event id: {event_id}")
    except Exception as e:
        print(f"  parse error: {e}")
if event_id:
    for label, url in [
        ("LiveScore scoreboard", f"https://prod-public-api.livescore.com/v1/api/app/scoreboard/soccer/{event_id}"),
        ("LiveScore match", f"https://prod-public-api.livescore.com/v1/api/app/match/soccer/{event_id}"),
    ]:
        b = fetch(label, url)
        if b:
            txt = b.decode("utf-8", "ignore").lower()
            print(f"  corner present: {'corner' in txt} | head: {b[:150]!r}")

# 4) Other score sites reachability
fetch("AiScore home", "https://www.aiscore.com/")
fetch("BBC football scores", "https://www.bbc.com/sport/football/scores-fixtures")
print("DONE")
