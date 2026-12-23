import http.cookiejar, re, urllib.error, urllib.parse, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
           "Accept-Language": "en-US,en;q=0.9"}
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
page = opener.open(urllib.request.Request("https://lv.scoremer.com/", headers=HEADERS), timeout=20).read().decode("utf-8", "ignore")
csrf = re.search(r"csrf_token': '([^']+)'", page).group(1)
url = "https://lv.scoremer.com/ajax/score/data?" + urllib.parse.urlencode({"mt": 0, "csrf_token": csrf})
req = urllib.request.Request(url, headers={**HEADERS, "Referer": "https://lv.scoremer.com/",
    "X-Requested-With": "XMLHttpRequest", "Accept": "application/json, text/javascript, */*; q=0.01"})
try:
    r = opener.open(req, timeout=20)
    print("HTTP", r.status, r.read()[:300])
except urllib.error.HTTPError as e:
    body = e.read().decode("utf-8", "ignore")
    print("HTTP", e.code, "headers:", dict(e.headers))
    print("body:", " ".join(body[:600].split()))
print("DONE")
