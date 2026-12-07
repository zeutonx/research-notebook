# Research Notebook

A Quarto research documentation website by Abhinaash Tiwari, separate from [abhinaash.com.np](https://abhinaash.com.np/). Initial focus: gene regulation, mathematical optimization, optimal transport and geometric deep learning.

## Preview locally

Install [Quarto](https://quarto.org/docs/get-started/) and run `quarto preview` at the repository root. `quarto render` builds `_site/`. Python 3.10+ is sufficient to run the synthetic experiment and tests; no dependencies or data downloads are required for the website.

```bash
python -m unittest discover -s tests -v
python experiments/grn.py --gene A --dose -1
```

## Publish on GitHub Pages

Under **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source. Under **Actions**, run the `Render and deploy Quarto site` workflow if the first push did not deploy successfully. The workflow tests the example, renders Quarto, and deploys `_site/`. Check the deployed URL in the Pages settings. Do not copy the personal site's CNAME file.

## Add an entry

Create a `.qmd` file in `concepts/`, `papers/`, `projects/`, `notes/` or `research/`. Give it YAML front matter with a title, add it to the corresponding sidebar in `_quarto.yml`, and link it from that section's `index.qmd`. Use `$...$` and `$$...$$` for mathematics. Add BibTeX records to `references.bib` and cite using `@key`. Push changes to `main` for automatic publication.

## Research integrity

Reading notes are summaries, proposals are hypotheses and toy experiments are labelled as synthetic. The original review is cited by DOI, not redistributed. Real-data comparisons remain future work.
