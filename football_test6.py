import json, re, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
           "Referer": "https://lv.scoremer.com/", "X-Requested-With": "XMLHttpRequest"}
# 先睇 JS 點砌 ajax URL
req = urllib.request.Request("https://lv.scoremer.com/assets/js/scoremer.js?_=140", headers=HEADERS)
js = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
for m in re.finditer(r"/ajax/score/data", js):
    i = m.start()
    print("JS>>", " ".join(js[max(0,i-250):i+250].split()))
for url in ["https://lv.scoremer.com/ajax/score/data",
            "https://lv.scoremer.com/ajax/score/data?mt=0",
            "https://www.scoremer.com/ajax/score/data"]:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", "ignore")
            print(url, "HTTP", r.status, len(body), "bytes")
            print(" head:", " ".join(body[:400].split()))
            try:
                d = json.loads(body)
                print(" keys:", list(d.keys()) if isinstance(d, dict) else type(d))
                rs = d.get("rs") if isinstance(d, dict) else None
                if rs:
                    print(" races:", len(rs))
                    print(" sample:", json.dumps(rs[0], ensure_ascii=False)[:800])
            except Exception as e:
                print(" not json:", e)
    except Exception as e:
        print(url, "ERROR", e)
print("DONE")
