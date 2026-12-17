"""Download Lin Zhao's works from OpenAlex into scripts/publications/openalex/full_<author>.json.

OpenAlex splits the same person over several author profiles; all of them are listed here.
Usage (from the repo root): python -I scripts/publications/fetch_openalex.py [first_year] [last_year]
"""
import json
import os
import sys
import time
import urllib.request

AUTHORS = ["A5064240573", "A5015879217", "A5123663503", "A5127931096",
           "A5160010435", "A5162723110", "A5163357945", "A5169365325"]
first, last = (sys.argv[1:3] + ["2020", "2026"][len(sys.argv[1:3]):])[:2]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "openalex")
os.makedirs(out, exist_ok=True)
for a in AUTHORS:
    url = (f"https://api.openalex.org/works?filter=authorships.author.id:{a},"
           f"publication_year:{first}-{last}&per_page=200")
    data = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "core-lab-site"}), timeout=60))
    json.dump(data, open(os.path.join(out, f"full_{a}.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(a, len(data["results"]), "works")
    time.sleep(1)
