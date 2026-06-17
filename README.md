# Single Variable Calculus in the Age of AI

**Differential, Integral, and Series Methods with Python**

This repository contains a Quarto textbook package for a full 28-chapter modern single-variable calculus book.

Repository: <https://github.com/wanghemath/Book-CalculusSingle>

## Structure

```text
Book-CalculusSingle/
├── _quarto.yml
├── index.qmd
├── introduction.qmd
├── roadmap.qmd
├── chapters/
├── labs/
├── htmls/
├── appendices/
├── assets/
├── scripts/
├── references.bib
└── README.md
```

## Render locally

```bash
quarto preview
```

or

```bash
quarto render
```

The rendered website is written to `docs/`, which is convenient for GitHub Pages.

## Python environment

Install the recommended packages with:

```bash
pip install -r requirements.txt
```

## Development plan

1. Expand each chapter `.qmd` into a complete textbook chapter.
2. Replace placeholder notebooks in `labs/` with full Python labs.
3. Replace placeholder HTML files in `htmls/` with interactive visualizations.
4. Add figures, exercises, references, and solutions where appropriate.
5. Render and publish with GitHub Pages.
