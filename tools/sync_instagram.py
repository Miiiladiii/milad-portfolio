"""Pull the account's posts from the Instagram API and keep only the ones tagged for the site.

Needs env var IG_TOKEN (long-lived Instagram token, kept in GitHub Secrets; never print it).
Run:  IG_TOKEN=... python3 scripts/sync_instagram.py
Standard library only; Pillow is used for WebP/resize when it is installed.
"""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import select_posts, split_caption  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "ig"
API = "https://graph.instagram.com"
FIELDS = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp,children{media_type,media_url,thumbnail_url}"


def redact(msg, token):
    return str(msg).replace(token, "***") if token else str(msg)


def http_get(url, token, timeout=30):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; site-sync)"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        body = e.read()[:300].decode("utf-8", "replace")
        raise SystemExit(redact(f"HTTP {e.code} from Instagram: {body}", token))
    except Exception as e:  # network problems
        raise SystemExit(redact(f"request failed: {e}", token))


def api(path, token, **params):
    q = urllib.parse.urlencode({**params, "access_token": token})
    return json.loads(http_get(f"{API}/{path}?{q}", token))


def fetch_media(token, limit):
    media, url = [], None
    data = api("me/media", token, fields=FIELDS, limit=min(limit * 2, 50))
    while True:
        media += data.get("data", [])
        nxt = data.get("paging", {}).get("next")
        if not nxt or len(media) >= limit * 3:
            return media
        data = json.loads(http_get(nxt, token))


def refresh_token(token):
    """Best effort: extends a long-lived token. Never fatal."""
    try:
        q = urllib.parse.urlencode({"grant_type": "ig_refresh_token", "access_token": token})
        d = json.loads(urllib.request.urlopen(f"{API}/refresh_access_token?{q}", timeout=20).read())
        days = int(d.get("expires_in", 0)) // 86400
        print(f"token refreshed, valid for about {days} days")
    except Exception as e:
        print("token refresh skipped:", redact(e, token))


def image_urls(m):
    """All image URLs of a post (carousel children, or the single image / video thumbnail)."""
    def one(x):
        return x.get("thumbnail_url") if x.get("media_type") == "VIDEO" else x.get("media_url")
    kids = (m.get("children") or {}).get("data") or []
    urls = [one(k) for k in kids] or [one(m)]
    return [u for u in urls if u]


def save_image(raw, dest_base):
    """Save as WebP (max 1080px) if Pillow exists, else keep the JPEG. Returns file name."""
    try:
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        im.thumbnail((1080, 1350))
        name = dest_base + ".webp"
        im.save(IMG / name, "WEBP", quality=80, method=6)
        return name
    except ImportError:
        name = dest_base + ".jpg"
        (IMG / name).write_bytes(raw)
        return name


def from_behold(feed):
    """Convert a Behold JSON feed (public URL, no secret) to the Instagram-API shape used below."""
    def conv(x):
        kind = (x.get("mediaType") or "IMAGE").upper()
        d = {"id": str(x.get("id", "")), "caption": x.get("caption") or "", "media_type": kind,
             "media_url": x.get("mediaUrl"), "thumbnail_url": x.get("thumbnailUrl"),
             "permalink": x.get("permalink", ""), "timestamp": x.get("timestamp", "")}
        kids = x.get("children") or []
        if kids:
            d["children"] = {"data": [{"media_type": (k.get("mediaType") or "IMAGE").upper(),
                                       "media_url": k.get("mediaUrl"), "thumbnail_url": k.get("thumbnailUrl")} for k in kids]}
        return d
    return [conv(x) for x in feed.get("posts", [])], {"username": feed.get("username", ""), "name": ""}


def main():
    cfg = json.loads((ROOT / "data" / "instagram.json").read_text(encoding="utf-8"))
    token = os.environ.get("IG_TOKEN")
    if cfg.get("behold_feed"):
        media, me = from_behold(json.loads(http_get(cfg["behold_feed"], None)))
    elif token:
        refresh_token(token)
        me = api("me", token, fields="username,name")
        media = fetch_media(token, cfg["limit"])
    else:
        sys.exit("neither behold_feed nor IG_TOKEN is set")
    chosen = select_posts(media, cfg["required_hashtag"], cfg.get("hide", []), cfg.get("pin", []), cfg["limit"])
    print(f"{len(media)} posts fetched, {len(chosen)} tagged #{cfg['required_hashtag']}")
    if media and not chosen:
        print("no post has the hashtag yet; leaving data/posts.json untouched")
        return
    if not media:
        sys.exit("Instagram returned no posts; leaving data/posts.json untouched")

    IMG.mkdir(parents=True, exist_ok=True)
    posts, keep = [], set()
    for m in chosen:
        files = []
        for i, u in enumerate(image_urls(m)):
            base = f"{m['id']}-{i}"
            existing = next((p for p in IMG.glob(base + ".*")), None)
            name = existing.name if existing else save_image(http_get(u, token), base)
            files.append(f"assets/ig/{name}")
            keep.add(name)
        if not files:
            continue
        text, tags = split_caption(m.get("caption", ""), cfg["required_hashtag"])
        posts.append({"id": m["id"], "caption": text, "tags": tags, "images": files,
                      "type": m.get("media_type", "IMAGE"), "permalink": m["permalink"], "timestamp": m["timestamp"]})

    for p in IMG.glob("*"):
        if p.name not in keep:
            p.unlink()
    out = {"demo": False, "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "account": {"username": me.get("username", ""), "name": me.get("name", "")}, "posts": posts}
    (ROOT / "data" / "posts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {len(posts)} posts")


if __name__ == "__main__":
    main()
