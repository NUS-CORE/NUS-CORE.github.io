"""Build _bibliography/papers.bib for the CORE Lab site from OpenAlex records.

Usage (from the repo root):
    python -I scripts/publications/make_bib.py [openalex-json-dir] [output.bib]
Defaults: scripts/publications/openalex and _bibliography/papers.bib. See README.md here.
"""
import glob
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
src_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "openalex")
out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "..", "_bibliography", "papers.bib")

# Titles (lower-case prefixes) to drop: other people named Lin Zhao, or duplicates.
EXCLUDE = [
    "neural functional alignment space",
    "on the robustness of longevity risk",
    "vehicle-assisted edge caching",
    "the epigenetic regulation",
    "smart home environment quality",
    "a blind navigation algorithm",
    "design of ai traffic police",
    "double q-learning: new analysis",  # journal-less duplicate of the NeurIPS work
    "momentum q-learning with finite-sample",  # arXiv version of the UAI 2021 paper
]

# Venue name fragment -> (abbr, bibtex type, full venue name)
VENUES = [
    ("intelligent robots and systems", "IROS", "inproceedings", "IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)"),
    ("robotics and automation letters", "RA-L", "article", "IEEE Robotics and Automation Letters"),
    ("international conference on robotics and automation", "ICRA", "inproceedings", "IEEE International Conference on Robotics and Automation (ICRA)"),
    ("robotics: science and systems", "RSS", "inproceedings", "Robotics: Science and Systems (RSS)"),
    ("international conference on machine learning", "ICML", "inproceedings", "International Conference on Machine Learning (ICML)"),
    ("international conference on learning representations", "ICLR", "inproceedings", "International Conference on Learning Representations (ICLR)"),
    ("neural information processing systems", "NeurIPS", "inproceedings", "Advances in Neural Information Processing Systems (NeurIPS)"),
    ("aaai conference", "AAAI", "inproceedings", "AAAI Conference on Artificial Intelligence (AAAI)"),
    ("international joint conference on artificial intelligence", "IJCAI", "inproceedings", "International Joint Conference on Artificial Intelligence (IJCAI)"),
    ("conference on decision and control", "CDC", "inproceedings", "IEEE Conference on Decision and Control (CDC)"),
    ("american control conference", "ACC", "inproceedings", "American Control Conference (ACC)"),
    ("industrial electronics society", "IECON", "inproceedings", "Annual Conference of the IEEE Industrial Electronics Society (IECON)"),
    ("transactions on robotics", "T-RO", "article", "IEEE Transactions on Robotics"),
    ("transactions on automatic control", "TAC", "article", "IEEE Transactions on Automatic Control"),
    ("transactions on intelligent transportation", "T-ITS", "article", "IEEE Transactions on Intelligent Transportation Systems"),
    ("transactions on cybernetics", "T-Cyb", "article", "IEEE Transactions on Cybernetics"),
    ("automatica", "Automatica", "article", "Automatica"),
    ("science advances", "Sci. Adv.", "article", "Science Advances"),
    ("aerospace science and technology", "AST", "article", "Aerospace Science and Technology"),
    ("robust and nonlinear control", "IJRNC", "article", "International Journal of Robust and Nonlinear Control"),
    ("preprints.org", "Preprint", "misc", "Preprints.org"),
    ("arxiv", "arXiv", "misc", "arXiv preprint"),
]

# Title prefix -> extra fields. `website` points at the lab's own project pages.
EXTRA = {
    "safe multi-agent navigation via constrained hjb": dict(website="/assets/standalone/HJB-GNN/", preview="hjb_gnn.jpg", selected="true"),
    "sign: safety-aware image-goal navigation": dict(website="/assets/standalone/SIGN/", preview="sign.jpg", selected="true"),
    "mars-ftcp": dict(website="/assets/standalone/MARS-FTCP/", preview="mars_ftcp.jpg"),
    "mars-dragonfly": dict(website="/assets/standalone/MARS2/", preview="mars2.jpg"),
    "stabilization of nonlinear systems with state-dependent": dict(website="/assets/standalone/AxxBxu/", preview="axxbxu.jpg"),
    "vipo: value function inconsistency": dict(website="/assets/standalone/vipo/", preview="vipo.jpg", selected="true"),
    "neural moving horizon estimation for robust flight": dict(selected="true"),
    "finite-time analysis of actor-critic methods with deep": dict(selected="true"),
    "finite-time analysis of single-timescale actor-critic": dict(selected="true"),
    "transformars": dict(selected="true"),
    "aero-mppi": dict(selected="true"),
    "aeromanip-vla": dict(arxiv="2609.36915"),
}

# Code / video links, collected from the authors' pages (e.g. ruihuangnus.github.io).
LINKS = {
    "aeromanip-vla": dict(website="https://ruihuangnus.github.io/AeroManip-VLA-page/", preview="aeromanip.jpg",
                          code="https://github.com/RuiHuangNUS/AeroManip-VLA",
                          video="https://www.youtube.com/watch?v=1uljytfGFI4",
                          bilibili="https://www.bilibili.com/video/BV18Qad6oEY7"),
    "transformars": dict(arxiv="2509.14025", code="https://github.com/RuiHuangNUS/TransforMARS",
                         bilibili="https://www.bilibili.com/video/BV1P4Vh6AEaL"),
    "mars-ftcp": dict(arxiv="2503.09351", code="https://github.com/RuiHuangNUS/MARS-FTCP",
                      video="https://www.youtube.com/watch?v=H8Fmif7PbdM",
                      bilibili="https://www.bilibili.com/video/BV1vQuhzHEXj"),
    "robust self-reconfiguration": dict(arxiv="2503.09376", code="https://github.com/RuiHuangNUS/MARS-Reconfig",
                                        video="https://www.youtube.com/watch?v=R7IvXotEuXU",
                                        bilibili="https://www.bilibili.com/video/BV1ofJGzFEBg"),
    "aion:": dict(arxiv="2601.15614", code="https://github.com/Zichen-Yan/AION",
                  video="https://youtu.be/TgsUm6bb7zg", bilibili="https://www.bilibili.com/video/BV1coj86eEWF"),
    "aero-mppi": dict(arxiv="2509.17340", code="https://github.com/XinChen-stars/AERO_MPPI",
                      video="https://www.youtube.com/watch?v=Ao7u16MGATU",
                      bilibili="https://www.bilibili.com/video/BV1wSAwzBEZU"),
    "sign: safety-aware image-goal navigation": dict(arxiv="2508.12394", code="https://github.com/Zichen-Yan/SIGN",
                      video="https://www.youtube.com/watch?v=86hjDQnQ83Q",
                      bilibili="https://www.bilibili.com/video/BV1gs69BTEKo"),
}


# Title prefix -> internal topic area, used only to pick the Publications-page category.
THEMES = {
    "aero-mppi": "flight", "learning agile gate": "flight", "learning vision-based agile gap": "flight",
    "learning agile flight maneuvers": "flight", "omni-ign": "flight", "sign: safety-aware": "flight",
    "aion:": "flight", "macronav": "flight", "state predictor-based": "flight", "parallel collaborative": "multiagent",
    "robust self-reconfiguration": "modular", "mars-ftcp": "modular", "mars-dragonfly": "modular",
    "transformars": "modular", "auto-multilift": "modular multiagent",
    "safe multi-agent navigation": "multiagent", "diffcoord": "multiagent",
    "resilient safe stabilization": "multiagent", "tube-based robust": "estimation",
    "finite-time analysis": "rl", "on the convergence of continuous": "rl", "global optimality": "rl",
    "global convergence of two-timescale": "rl", "faster non-asymptotic": "rl", "finite-time theory": "rl",
    "deterministic policy gradient": "rl", "vipo": "rl", "taming ood": "rl", "target-aligned": "rl",
    "one-step sampler": "rl", "incremental policy iteration": "rl estimation", "low-complexity q-value": "rl",
    "safe reinforcement learning-based eco": "rl",
    "neural moving horizon": "estimation", "trust-region neural": "estimation", "differentiable moving horizon": "estimation",
    "diffpf": "estimation", "dnd filter": "estimation", "stabilization of nonlinear systems": "estimation",
    "on the optimization landscape": "estimation rl", "optimization landscape": "estimation rl",
    "unifying performance": "estimation", "unified mapping": "estimation", "exponential tracking": "estimation",
    "aeromanip-vla": "embodied", "langgap": "embodied", "camera is all you need": "embodied",
    "from instruction following": "embodied", "reco:": "embodied", "octopus-inspired": "embodied",
}

# Two UAI papers that OpenAlex does not index under the author profile.
MANUAL = [
    dict(key="weng2021momentum", type="inproceedings", title="Finite-Time Theory for Momentum Q-learning",
         author="Weng, Bowen and Xiong, Huaqing and Zhao, Lin and Liang, Yingbin and Zhang, Wei",
         booktitle="Conference on Uncertainty in Artificial Intelligence (UAI)", year="2021", abbr="UAI"),
    dict(key="xiong2022deterministic", type="inproceedings", title="Deterministic Policy Gradient: Convergence Analysis",
         author="Xiong, Huaqing and Xu, Tengyu and Zhao, Lin and Liang, Yingbin and Zhang, Wei",
         booktitle="Conference on Uncertainty in Artificial Intelligence (UAI)", year="2022", abbr="UAI"),
]


def ascii_fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


# OpenAlex names that are wrong or in family-given order, checked against the lab's project pages.
NAME_FIX = {
    "Xiujun Shu": "Shu, Xinguo",
    "Sun Yi": "Sun, Yi",
}


def bib_name(display):
    if display in NAME_FIX:
        return NAME_FIX[display]
    if "," in display:  # already "Family, Given"
        return display.strip()
    parts = display.split()
    if len(parts) == 1:
        return parts[0]
    return f"{parts[-1]}, {' '.join(parts[:-1])}"


def tex_escape(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")


def find_venue(name, ptype):
    low = (name or "").lower()
    for frag, abbr, btype, full in VENUES:
        if frag in low:
            return abbr, btype, full
    if ptype == "preprint":
        return "arXiv", "misc", "arXiv preprint"
    return None, "article", name


records = {}
for f in sorted(glob.glob(f"{src_dir}/full_*.json")):
    for w in json.load(open(f, encoding="utf-8"))["results"]:
        title = (w.get("title") or "").strip()
        low = title.lower()
        if not title or any(low.startswith(x) for x in EXCLUDE):
            continue
        names = [a["author"]["display_name"] for a in w["authorships"]]
        lz = [a for a in w["authorships"] if a["author"]["display_name"] == "Lin Zhao"]
        insts = " ".join(i["display_name"] for a in lz for i in a["institutions"])
        # Keep only works whose Lin Zhao is the NUS one (fragment profiles mix people).
        if f.endswith("A5015879217.json") and "National University of Singapore" not in insts:
            continue
        key_title = re.sub(r"[^a-z0-9]", "", low)
        prev = records.get(key_title)
        # Prefer the peer-reviewed record over a preprint duplicate.
        if prev and prev["type"] != "preprint":
            continue
        records[key_title] = dict(
            title=title, names=names, year=w["publication_year"], type=w["type"],
            venue=((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
            doi=(w.get("doi") or "").replace("https://doi.org/", ""),
            url=(w.get("primary_location") or {}).get("landing_page_url") or "",
            biblio=w.get("biblio") or {},
        )

entries = []
used_keys = set()
for r in records.values():
    abbr, btype, full = find_venue(r["venue"], r["type"])
    first_last = ascii_fold(r["names"][0].split()[-1]).lower()
    word = next((ascii_fold(t).lower() for t in re.findall(r"[A-Za-z]+", r["title"]) if len(t) > 3 and t.lower() not in {"with", "from", "using", "under", "towards", "toward"}), "paper")
    key = f"{re.sub('[^a-z]', '', first_last)}{r['year']}{word}"
    while key in used_keys:
        key += "b"
    used_keys.add(key)
    e = dict(key=key, type=btype, title=tex_escape(r["title"]),
             author=" and ".join(bib_name(n) for n in r["names"]), year=str(r["year"]))
    if btype == "inproceedings":
        e["booktitle"] = full
    elif btype == "article":
        e["journal"] = full
        b = r["biblio"]
        if b.get("volume"):
            e["volume"] = b["volume"]
        if b.get("issue"):
            e["number"] = b["issue"]
        if b.get("first_page") and b.get("last_page"):
            e["pages"] = f"{b['first_page']}--{b['last_page']}"
    else:
        e["howpublished"] = full
    if abbr:
        e["abbr"] = abbr
    m = re.search(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", r["url"]) or re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", r["doi"].lower())
    if m:
        e["arxiv"] = m.group(1)
    elif r["doi"]:
        e["doi"] = r["doi"]
    elif r["url"]:
        e["html"] = r["url"]
    low = r["title"].lower()
    for prefix, extra in EXTRA.items():
        if low.startswith(prefix):
            e.update(extra)
    for prefix, extra in LINKS.items():
        if low.startswith(prefix):
            e.update(extra)
    th = next((v for k, v in THEMES.items() if low.startswith(k)), None)
    if th:
        e["_area"] = th
    e["bibtex_show"] = "true"
    entries.append(e)

for m in MANUAL:
    e = dict(m)
    e["_area"] = "rl"
    e["bibtex_show"] = "true"
    entries.append(e)

# Publications-page category: robotics / control / learning (learning = RL theory and algorithms).
# Default comes from the research theme; the overrides below are title prefixes.
CATEGORY_OVERRIDE = {
    # robotics: estimators and controllers built and tested for robots
    "neural moving horizon": "robotics", "trust-region neural": "robotics",
    "differentiable moving horizon": "robotics", "diffpf": "robotics", "dnd filter": "robotics",
    "state predictor-based": "robotics", "parallel collaborative": "robotics",
    "safe multi-agent navigation": "robotics", "diffcoord": "robotics", "auto-multilift": "robotics",
    # control: control theory, including RL used as a control-design tool with stability guarantees
    "resilient safe stabilization": "control", "tube-based robust": "control",
    "incremental policy iteration": "control", "low-complexity q-value": "control",
    "safe reinforcement learning-based eco": "control", "on the optimization landscape": "control",
    "optimization landscape": "control", "unified mapping": "control",
}
for e in entries:
    low = e["title"].lower()
    cat = next((v for k, v in CATEGORY_OVERRIDE.items() if low.startswith(k)), None)
    if not cat:
        themes = e.get("_area", "")
        if any(t in themes for t in ("flight", "modular", "multiagent", "embodied")):
            cat = "robotics"
        elif "rl" in themes.split():
            cat = "learning"
        else:
            cat = "control"
    e["category"] = cat

# Research pages (_projects/): title prefix -> one or more of
# navigation, control, agile, multiagent, embodied. A paper may sit on several pages.
RESEARCH = {
    # navigation
    "sign: safety-aware": "navigation", "omni-ign": "navigation", "aion:": "navigation",
    "macronav": "navigation", "aero-mppi": "navigation agile",
    "from instruction following": "navigation embodied",
    "safe multi-agent navigation": "navigation multiagent",
    # agile flight
    "learning agile gate": "agile", "learning vision-based agile gap": "agile",
    "learning agile flight maneuvers": "agile", "mars-ftcp": "agile multiagent",
    "mars-dragonfly": "agile multiagent", "state predictor-based": "agile",
    "neural moving horizon": "agile", "differentiable moving horizon": "agile",
    # control theory (pure theory: TAC, CDC, ACC, Automatica, T-Cyb, ...)
    "trust-region neural": "agile",
    "robust self-reconfiguration": "multiagent", "transformars": "multiagent",
    "stabilization of nonlinear systems": "control", "on the optimization landscape": "control",
    "optimization landscape": "control", "unifying performance": "control", "unified mapping": "control",
    "exponential tracking": "control", "resilient safe stabilization": "control",
    "tube-based robust": "control", "incremental policy iteration": "control",
    "low-complexity q-value": "control", "safe reinforcement learning-based eco": "control",
    # multi-agent
    "diffcoord": "multiagent", "auto-multilift": "multiagent", "parallel collaborative": "multiagent",
    # embodied AI
    "aeromanip-vla": "embodied", "langgap": "embodied", "camera is all you need": "embodied",
    "reco:": "embodied", "octopus-inspired": "embodied",
}
for e in entries:
    low = e["title"].lower()
    tags = [v for k, v in RESEARCH.items() if low.startswith(k)]
    if tags:
        e["themes"] = " ".join(dict.fromkeys(" ".join(tags).split()))
    else:
        e.pop("themes", None)

# Thumbnails, code links and arXiv IDs keyed by bib key (pubs/media.json, built from arXiv / PDFs / author repos).
import json as _json, os as _os
_media = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "media.json"), encoding="utf-8"))
for e in entries:
    for k, v in _media.get(e["key"], {}).items():
        e.setdefault(k, v)

ORDER = ["title", "author", "booktitle", "journal", "howpublished", "volume", "number", "pages", "year",
         "doi", "arxiv", "html", "website", "code", "video", "bilibili", "abbr", "preview", "selected", "themes", "category", "bibtex_show"]
entries.sort(key=lambda e: (-int(e["year"]), e["title"].lower()))
with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("---\n---\n\n")
    fh.write("% Generated from OpenAlex (Lin Zhao, NUS) and curated by hand.\n")
    fh.write("% Fields used by al-folio: abbr, selected, preview, website, arxiv, pdf, code, video, award.\n\n")
    for e in entries:
        fh.write(f"@{e['type']}{{{e['key']},\n")
        for k in ORDER:
            if k in e:
                fh.write(f"  {k} = {{{e[k]}}},\n")
        fh.write("}\n\n")
print(len(entries), "entries written")
for e in entries:
    print(f'{e.get("themes", "-"):22}', e["category"][:5], e.get("abbr"), "|", e["title"][:60])
