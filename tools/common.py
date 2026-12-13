"""Shared helpers (standard library only)."""
import re

ZWNJ = "‌"


def norm(s):
    return (s or "").replace(ZWNJ, "_").replace("ي", "ی").replace("ك", "ک")


def _tag_re(tag):
    t = re.escape(norm(tag).lstrip("#"))
    return re.compile(r"#" + t + r"(?![\w؀-ۿ])", re.IGNORECASE)


def has_tag(caption, tag):
    """True if the caption contains #tag as a whole hashtag."""
    return bool(_tag_re(tag).search(norm(caption)))


def split_caption(caption, required):
    """Return (clean_text, other_tags). The required hashtag is removed from the text."""
    text = _tag_re(required).sub("", norm(caption))
    tags = []
    for m in re.finditer(r"#([\w؀-ۿ]+)", text):
        t = m.group(1).replace("_", " ").strip()
        if t and t not in tags:
            tags.append(t)
    clean = re.sub(r"#[\w؀-ۿ]+", "", text)
    clean = re.sub(r"[ \t]+\n", "\n", clean)
    clean = re.sub(r"\n{3,}", "\n\n", clean).strip()
    return clean, tags


def select_posts(media, required, hide=(), pin=(), limit=60):
    """Keep posts with the required hashtag, drop hidden ids, put pinned ids first."""
    hide, pin = set(hide), list(pin)
    kept = [m for m in media if m.get("id") not in hide and has_tag(m.get("caption", ""), required)]
    order = {pid: i for i, pid in enumerate(pin)}
    pinned = [m for m in kept if m["id"] in order]
    rest = sorted([m for m in kept if m["id"] not in order], key=lambda m: m.get("timestamp", ""), reverse=True)
    return (pinned + rest)[:limit]


def g2j(gy, gm, gd):
    """Gregorian to Jalali (Persian) date."""
    gdm = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 + gd + gdm[gm - 1]
    jy = -1595 + 33 * (days // 12053)
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm, jd = 1 + days // 31, 1 + days % 31
    else:
        jm, jd = 7 + (days - 186) // 30, 1 + (days - 186) % 30
    return jy, jm, jd


MONTHS = ["", "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_date(iso):
    """'2026-12-12T10:00:00+0000' -> '۲۱ آذر ۱۴۰۵'"""
    y, m, d = int(iso[0:4]), int(iso[5:7]), int(iso[8:10])
    jy, jm, jd = g2j(y, m, d)
    return f"{jd} {MONTHS[jm]} {jy}".translate(_FA)
