"""Checks every link of the list. A dead link gives an error, a site that only blocks robots gives a note."""
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

BROWSER = {"User-Agent": "Mozilla/5.0 (compatible; awesome-wetlands link check)"}
DEAD = {404, 410}


def ask(url, headers):
    for wait in (2, 6, 0):
        try:
            r = requests.get(url, headers=headers, timeout=30)
            if r.status_code != 429 and r.status_code < 500:
                return r
        except requests.RequestException:
            r = None
        time.sleep(wait)
    return r


def check(url):
    repo = re.fullmatch(r"https://github\.com/([^/]+/[^/]+)", url)
    if repo:
        token = os.environ.get("GITHUB_TOKEN")
        r = ask(f"https://api.github.com/repos/{repo[1]}", {"Authorization": f"Bearer {token}"} if token else {})
        if r is not None and r.ok:
            d = r.json()
            if d["archived"]:
                return url, "dead", "archived"
            if d["full_name"].lower() != repo[1].lower():
                return url, "dead", f"moved to {d['full_name']}"
            return url, "ok", ""
    elif "//doi.org/" in url:                      # publishers block robots, the DOI service does not
        r = ask("https://doi.org/api/handles/" + url.split("doi.org/")[1], BROWSER)
    else:
        r = ask(url, BROWSER)
    if r is None:
        return url, "note", "no answer"
    if r.status_code in DEAD:
        return url, "dead", str(r.status_code)
    return url, "ok" if r.ok else "note", "" if r.ok else str(r.status_code)


text = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
links = [u for u in dict.fromkeys(re.findall(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", text)) if "/issues/" not in u]
with ThreadPoolExecutor(8) as pool:
    results = list(pool.map(check, links))
for url, state, why in results:
    if state != "ok":
        print(f"{state}: {url} ({why})")
dead = sum(s == "dead" for _, s, _ in results)
print(f"{len(links)} links, {dead} dead")
sys.exit(dead > 0)
