#!/usr/bin/env python3
"""Lee los comentarios públicos de los últimos Shorts de un canal (sin login).
Uso: python3 studio/engine/comentarios.py @handle [N=8]
Saca: título, visitas y comentarios (@autor :: texto) de los N Shorts más recientes."""
import json, re, sys, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
      "Accept-Language": "es-ES"}

def get(u, data=None):
    h = dict(UA, **({"Content-Type": "application/json"} if data else {}))
    return urllib.request.urlopen(urllib.request.Request(u, data=data, headers=h), timeout=30).read().decode()

def initial(h):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    return json.loads(m.group(1)) if m else {}

def find(o, key):
    if isinstance(o, dict):
        if key in o: yield o[key]
        for v in o.values(): yield from find(v, key)
    elif isinstance(o, list):
        for v in o: yield from find(v, key)

def shorts(handle):
    d = initial(get(f"https://www.youtube.com/{handle}/shorts"))
    res = []
    for s in find(d, "shortsLockupViewModel"):
        vid = next(find(s, "videoId"), None)
        txt = s.get("accessibilityText", "")
        if vid and (vid, txt) not in res: res.append((vid, txt))
    return res

def comments(vid):
    h = get(f"https://www.youtube.com/watch?v={vid}")
    key = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', h).group(1)
    ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', h).group(1)
    toks = re.findall(r'"continuationCommand":\{"token":"([^"]+)","request":"CONTINUATION_REQUEST_TYPE_WATCH_NEXT"', h)
    out, seen, tok, pages = [], set(), (toks[-1] if toks else None), 0
    while tok and pages < 5:
        body = json.dumps({"context": {"client": {"clientName": "WEB", "clientVersion": ver, "hl": "es"}},
                           "continuation": tok}).encode()
        d = json.loads(get(f"https://www.youtube.com/youtubei/v1/next?key={key}", body))
        for p in find(d, "commentEntityPayload"):
            k = p.get("properties", {}).get("commentId")
            if k in seen: continue
            seen.add(k)
            out.append((p["author"]["displayName"], p["properties"]["content"]["content"].replace("\n", " ")))
        nxt = [c["token"] for c in find(d, "continuationCommand") if c.get("request") == "CONTINUATION_REQUEST_TYPE_WATCH_NEXT"]
        tok = nxt[-1] if nxt and nxt[-1] != tok else None
        pages += 1
    return out

if __name__ == "__main__":
    handle = sys.argv[1] if sys.argv[1].startswith("@") else "@" + sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    for vid, txt in shorts(handle)[:n]:
        print(f"\n## {txt.replace(' - reproducir Short', '')}  [{vid}]")
        for intento in range(4):
            try:
                for a, c in comments(vid): print(f"{a} :: {c}")
                break
            except Exception as e:
                if intento == 3: print(f"(no se pudieron leer: {type(e).__name__})")
                time.sleep(3)
