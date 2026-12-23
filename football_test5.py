import re, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
           "Referer": "https://lv.scoremer.com/"}
for path in ["/assets/js/scoremer.js?_=140", "/assets/js/app.min.js?_=13"]:
    try:
        req = urllib.request.Request("https://lv.scoremer.com" + path, headers=HEADERS)
        body = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
        print(path, "bytes", len(body))
        urls = sorted(set(re.findall(r'["\'](/[A-Za-z0-9_\-/\.\?\=&%]+)["\']', body)))
        print(" paths:", [u for u in urls if any(k in u for k in ("live","match","corner","ajax","api","score","data"))][:40])
        for kw in ["ajax", "getJSON", "corner"]:
            for m in list(re.finditer(kw, body, re.I))[:2]:
                i = m.start()
                print(" ", kw, ">>", " ".join(body[max(0,i-100):i+180].split()))
    except Exception as e:
        print(path, "ERROR", e)
print("DONE")
