import http.cookiejar, json, re, urllib.parse, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
           "Accept": "application/json, text/javascript, */*; q=0.01",
           "Accept-Language": "en-US,en;q=0.9"}
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
page = opener.open(urllib.request.Request("https://lv.scoremer.com/", headers=HEADERS), timeout=20).read().decode("utf-8", "ignore")
csrf = re.search(r"csrf_token': '([^']+)'", page).group(1)
print("csrf", csrf, "cookies", [(c.name, c.value[:12]) for c in jar])

def attempt(label, req):
    try:
        with opener.open(req, timeout=20) as r:
            body = r.read().decode("utf-8", "ignore")
            print(label, "HTTP", r.status, len(body), "head:", " ".join(body[:300].split()))
            try:
                d = json.loads(body); rs = d.get("rs") or []
                print(" keys", list(d.keys()), "races", len(rs))
                if rs: print(" sample", json.dumps(rs[0], ensure_ascii=False)[:900])
            except Exception: pass
    except Exception as e:
        print(label, "ERROR", e)

base = {**HEADERS, "Referer": "https://lv.scoremer.com/", "X-Requested-With": "XMLHttpRequest"}
data = urllib.parse.urlencode({"mt": 0, "csrf_token": csrf}).encode()
attempt("POST form", urllib.request.Request("https://lv.scoremer.com/ajax/score/data", data=data,
        headers={**base, "Content-Type": "application/x-www-form-urlencoded"}))
attempt("GET full", urllib.request.Request(
    "https://lv.scoremer.com/ajax/score/data?" + urllib.parse.urlencode({"mt": 0, "csrf_token": csrf}),
    headers=base))
print("DONE")
