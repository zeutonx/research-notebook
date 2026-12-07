# Research Notebook

My learning notes on computational biology (gene regulation, single-cell perturbation modelling) and the maths behind it: optimization, optimal transport and graph learning.

Site: <https://zeutonx.github.io/research-notebook/> (built with Quarto, deployed from `main`). Personal site: [abhinaash.com.np](https://abhinaash.com.np/).

## Layout

| Path | Contents |
|---|---|
| `index.qmd` | Home page |
| `roadmap.qmd` | Study plan: phases, readings, exercises, schedule |
| `concepts/` | Biology topics I'm working through |
| `papers/` | Reading list and paper notes |
| `notes/` | Maths notes (optimal transport, graph learning) |
| `projects/` | Small computational exercises |
| `research/` | Research questions, once I have some |
| `experiments/` | Python code used by the project pages |
| `tests/` | Unit tests for `experiments/` |

## Running locally

Requires [Quarto](https://quarto.org/docs/get-started/) and Python 3.10+. No extra Python packages are needed.

```bash
quarto preview          # live preview
quarto render           # build into _site/
```

```bash
python -m unittest discover -s tests -v
python experiments/grn.py --gene A --dose -1
```

## Deploying

Pushing to `main` runs `.github/workflows/pages.yml`, which runs the tests, renders the site and deploys it. Pages must be set to "GitHub Actions" under Settings → Pages.

## Adding a page

1. Create a `.qmd` file in the right folder.
2. Link it from that folder's `index.qmd`.
3. Add it to the sidebar in `_quarto.yml`.

For a paper note, copy `papers/_template.qmd` (it is excluded from rendering) and add a row to `papers/index.qmd`.

Citations go in `references.bib` and are cited as `@key` or `[@key]`. The existing entries were pulled from doi.org.
