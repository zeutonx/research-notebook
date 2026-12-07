# Research Notebook

A beginner's learning journal for computational biology, gene regulation, and single-cell perturbation modelling, connected to mathematical optimization, optimal transport and geometric deep learning.

The website is built with Quarto. It is separate from [abhinaash.com.np](https://abhinaash.com.np/).

## Current status

- Learning the foundational concepts.
- Initial paper on the reading list; no completed paper comprehensions yet.
- No research question formulated yet.
- No completed personal computational projects or biological results.

The initial study guides and synthetic starter example were prepared with AI assistance. They are reference material, not evidence of completed reading, research, or independently authored experiments.

## Preview locally

Install [Quarto](https://quarto.org/docs/get-started/) and run `quarto preview` in the repository root. `quarto render` builds `_site/`.

The supplied synthetic example can be explored using Python 3.10+:
```bash
python -m unittest discover -s tests -v
python experiments/grn.py --gene A --dose -1
```

## Publish

In Settings → Pages, choose GitHub Actions. The workflow renders and deploys the site from main. See the Actions tab for its status.

## Adding notes

Create a .qmd page and link it in the section index and _quarto.yml. Record actual progress as it happens. Keep reading lists separate from completed summaries, and distinguish exercises from completed research.
