"""Build words.js and download photos for words that have no emoji.

    python3 tools/fetch_images.py            # fetch missing photos, rebuild words.js
    python3 tools/fetch_images.py --only-js  # just rebuild words.js

Photos come from each Wikipedia article's lead image (Wikimedia Commons) and
are saved to assets/photos/LS###.jpg with their credits in
assets/photos/credits.json. Files you put in assets/images/ override them.
"""
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from word_data import LEVELS, rows  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "assets" / "photos"
UA = "vocab-game-builder/1.0 (educational word game; image fetch script)"
SIZE = 520


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
                return data if binary else json.loads(data)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500 or attempt == 4:
                raise
            time.sleep(15 * (attempt + 1))  # rate limited: back off
        except urllib.error.URLError:
            if attempt == 4:
                raise
            time.sleep(5)


def strip_html(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def chunks(xs, n=40):
    for i in range(0, len(xs), n):
        yield xs[i:i + n]


def api(host, **params):
    params.update(action="query", format="json", formatversion="2")
    return get(f"https://{host}/w/api.php?" + urllib.parse.urlencode(params))


def lead_images(titles):
    """Wikipedia article title -> Commons file name of its lead image (one request per 40)."""
    found = {}
    for part in chunks(titles):
        q = api("en.wikipedia.org", prop="pageimages", piprop="name", redirects="1", titles="|".join(part))["query"]
        alias = {t: t for t in part}
        for kind in ("normalized", "redirects"):
            for m in q.get(kind, []):
                for k, v in alias.items():
                    if v == m["from"]:
                        alias[k] = m["to"]
        names = {pg["title"]: pg.get("pageimage") for pg in q.get("pages", [])}
        for t in part:
            if names.get(alias[t]):
                found[t] = "File:" + names[alias[t]]
        time.sleep(1)
    return found


def file_info(files):
    """Commons file title -> (960px thumbnail url, extmetadata)."""
    info = {}
    for part in chunks(files):
        q = api("commons.wikimedia.org", prop="imageinfo", iiprop="url|extmetadata", iiurlwidth="960",
                redirects="1", titles="|".join(part))["query"]
        alias = {t: t for t in part}
        for m in q.get("normalized", []) + q.get("redirects", []):
            for k, v in alias.items():
                if v == m["from"]:
                    alias[k] = m["to"]
        pages = {pg["title"]: pg for pg in q.get("pages", [])}
        for t in part:
            pg = pages.get(alias[t])
            if pg and pg.get("imageinfo"):
                ii = pg["imageinfo"][0]
                info[t] = (ii.get("thumburl") or ii["url"], ii.get("extmetadata", {}))
        time.sleep(1)
    return info


def fetch_all(todo, credits):
    """todo: rows whose photo is missing or whose source changed."""
    wiki_titles = [r["wiki"] for r in todo if not r["wiki"].startswith("File:")]
    lead = lead_images(wiki_titles)
    file_of = {r["id"]: (r["wiki"] if r["wiki"].startswith("File:") else lead.get(r["wiki"])) for r in todo}
    info = file_info(sorted({f for f in file_of.values() if f}))
    for r in todo:
        f = file_of[r["id"]]
        if not f or f not in info:
            print(r["id"], r["word"], "-> NO IMAGE for", r["wiki"])
            continue
        url, meta = info[f]
        try:
            raw = get(url, binary=True)
        except Exception as e:  # noqa: BLE001
            print(r["id"], r["word"], "-> FAILED", e)
            continue
        img = Image.open(io.BytesIO(raw)).convert("RGB")
        img.thumbnail((SIZE, SIZE))
        img.save(PHOTOS / f"{r['id']}.jpg", "JPEG", quality=84, optimize=True)
        credits[r["id"]] = {
            "word": r["word"],
            "file": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(f.replace(" ", "_")),
            "author": strip_html(meta.get("Artist", {}).get("value")),
            "license": strip_html(meta.get("LicenseShortName", {}).get("value")),
            "article": r["wiki"],
        }
        print(r["id"], r["word"], "-> ok")
        time.sleep(1.2)


def write_js(all_rows, credits):
    words = []
    for r in all_rows:
        w = {"id": r["id"], "word": r["word"], "level": r["level"], "cat": r["cat"]}
        if r["emoji"]:
            w["emoji"] = r["emoji"]
        if (ROOT / "assets" / "art" / f"{r['id']}.jpg").exists():
            w["art"] = f"assets/art/{r['id']}.jpg"
        if r["wiki"] and (PHOTOS / f"{r['id']}.jpg").exists():
            w["photo"] = f"assets/photos/{r['id']}.jpg"
            c = credits.get(r["id"], {})
            author = re.sub(r"\s+", " ", c.get("author", ""))[:60]
            w["credit"] = ", ".join(x for x in [author, c.get("license", "")] if x) or "Wikimedia Commons"
            w["src"] = c.get("file", "")
        words.append(w)
    js = (
        "// Generated by tools/fetch_images.py from tools/word_data.py. Do not edit by hand.\n"
        f"window.LEVELS = {json.dumps(LEVELS)};\n"
        "window.WORDS = [\n"
        + ",\n".join("  " + json.dumps(w, ensure_ascii=False) for w in words)
        + "\n];\n"
    )
    (ROOT / "words.js").write_text(js, encoding="utf-8")
    print(f"words.js: {len(words)} words")


def main():
    all_rows = list(rows())
    assert len(all_rows) == 300, len(all_rows)
    PHOTOS.mkdir(parents=True, exist_ok=True)
    cred_path = PHOTOS / "credits.json"
    credits = json.loads(cred_path.read_text()) if cred_path.exists() else {}
    if "--only-js" not in sys.argv:
        todo = [r for r in all_rows if r["wiki"] and not (
            (PHOTOS / f"{r['id']}.jpg").exists() and credits.get(r["id"], {}).get("article") == r["wiki"])]
        print(len(todo), "photos to fetch")
        try:
            fetch_all(todo, credits)
        finally:
            cred_path.write_text(json.dumps(credits, indent=1, ensure_ascii=False))
    write_js(all_rows, credits)


if __name__ == "__main__":
    main()
