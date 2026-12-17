# Publication list tools

These scripts build `_bibliography/papers.bib` and the thumbnails in
`assets/img/publication_preview/`. The folder is excluded from the published site (`exclude:` in `_config.yml`).
Run every command from the repo root with `python -I`; set `PYTHONIOENCODING=utf-8` on Windows.

## Regenerate papers.bib

```
python -I scripts/publications/make_bib.py
```

Reads the OpenAlex cache in `openalex/` and `media.json`, writes `_bibliography/papers.bib`.
Hand-curated tables in `make_bib.py`:

| Table | What it controls |
| --- | --- |
| `EXCLUDE` | titles to drop (other people named Lin Zhao, duplicates) |
| `VENUES` | venue → badge abbreviation |
| `EXTRA` | project-page `website`, hand-made `preview`, `selected` |
| `LINKS` | `code`, `video` (YouTube), `bilibili`, `arxiv` collected from authors' pages |
| `CATEGORY_OVERRIDE` | Publications-page section: control / robotics / learning |
| `RESEARCH` | research-theme tags (`themes`) used by the `/research/*` pages and homepage counts |
| `NAME_FIX` | author names OpenAlex gets wrong |
| `MANUAL` | papers OpenAlex does not index (two UAI papers) |

`media.json` (keyed by bib key) adds thumbnails, verified code links and arXiv IDs found by title search.
Values already set by the tables above win.

## Add new papers

1. `python -I scripts/publications/fetch_openalex.py` refreshes `openalex/` (default years 2020–2026; pass
   `first last` to change). Check new authors' profiles if the PI's papers are split across OpenAlex IDs.
2. Run `make_bib.py`, then add the new titles to `RESEARCH` / `CATEGORY_OVERRIDE` / `EXCLUDE` as needed.
3. Thumbnails and code links (from `scripts/publications/thumbs/`):
   - `python -I find_arxiv.py ../../../_bibliography/papers.bib` finds arXiv IDs by exact title → `arxiv_ids.json`
   - `python -I grab.py` then `python -I figs.py` collect GitHub links and Figure 1 from arXiv HTML → `grab.json`
   - `python -I pdffig.py` crops Figure 1 from PDFs listed in its `SRC` table → `pdffig.json`
   - `python -I make_previews.py` writes the missing thumbnails (generated tile when no figure exists)
   - Check the GitHub candidates in `grab.json` by hand (papers also cite other groups' repos), then add
     `preview`, `code` and `arxiv` for the new keys to `../media.json` and rerun `make_bib.py`.
