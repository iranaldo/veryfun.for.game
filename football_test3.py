import urllib.request

URLS = [
    "https://lv.scoremer.com/",
    "https://www.scoremer.com/",
    "https://www.flashscore.com/",
    "https://www.flashscore.com/x/feed/f_1_0_3_en_1",
]
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Accept": "text/html,application/json",
}
for url in URLS:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", "ignore")
            print(url, "HTTP", r.status, len(body), "bytes",
                  "corner:", "corner" in body.lower())
            print("  head:", " ".join(body[:200].split()))
    except Exception as e:
        print(url, "ERROR", e)
print("DONE")
