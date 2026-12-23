import re, urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
req = urllib.request.Request("https://lv.scoremer.com/", headers=HEADERS)
body = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
print("bytes", len(body))
print("scripts:", re.findall(r'<script[^>]+src="([^"]+)"', body)[:20])
urls = sorted(set(re.findall(r'https?://[^\s"\'<>]+', body)))
print("urls sample:", [u for u in urls if "scoremer" in u][:30])
for kw in ["corner", "ajax", "api", "live", "match"]:
    idx = [m.start() for m in re.finditer(kw, body, re.I)][:3]
    for i in idx:
        print(kw, ">>", " ".join(body[max(0,i-120):i+200].split()))
print("DONE")
