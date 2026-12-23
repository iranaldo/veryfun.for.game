import http.cookiejar, json, re, urllib.parse, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
page = opener.open(urllib.request.Request("https://lv.scoremer.com/", headers=HEADERS), timeout=20).read().decode("utf-8", "ignore")
print("page bytes", len(page), "cookies", [c.name for c in jar])
m = re.search(r"DS_config\s*=\s*(\{.*?\});", page, re.S)
print("DS_config found:", bool(m))
csrf = ""
if m:
    print("DS_config head:", " ".join(m.group(1)[:400].split()))
    cm = re.search(r"csrf_token['\"]?\s*[:=]\s*['\"]([^'\"]+)['\"]", m.group(1))
    csrf = cm.group(1) if cm else ""
print("csrf len", len(csrf))
params = urllib.parse.urlencode({"mt": 0, "csrf_token": csrf})
url = "https://lv.scoremer.com/ajax/score/data?" + params
try:
    req = urllib.request.Request(url, headers={**HEADERS, "Referer": "https://lv.scoremer.com/", "X-Requested-With": "XMLHttpRequest"})
    with opener.open(req, timeout=20) as r:
        body = r.read().decode("utf-8", "ignore")
        print("ajax HTTP", r.status, len(body), "bytes")
        print("head:", " ".join(body[:400].split()))
        d = json.loads(body)
        print("keys:", list(d.keys()))
        rs = d.get("rs") or []
        print("races:", len(rs))
        if rs:
            print("sample:", json.dumps(rs[0], ensure_ascii=False)[:1000])
except Exception as e:
    print("ajax ERROR", e)
print("DONE")
