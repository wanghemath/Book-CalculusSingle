# Single Variable Calculus in the Age of AI

**Differential, Integral, and Series Methods with Python**

This repository contains a complete Quarto book project for a modern single-variable calculus textbook.  The book develops the classical core of calculus—functions, limits, derivatives, integrals, differential equations, sequences, and series—while connecting the material to computation, data science, probability, numerical methods, and artificial intelligence.

The project is designed for independent study, classroom use, and future expansion into interactive web and app-based learning resources.

- **Website:** <https://wanghemath.github.io/Book-CalculusSingle/>
- **Repository:** <https://github.com/wanghemath/Book-CalculusSingle>
- **Author:** He Wang

## Project goals

This book treats calculus as a language for modeling change, accumulation, approximation, and learning.  It is intended to help students move beyond procedural calculation toward conceptual fluency and computational confidence.

The main goals are to:

- present single-variable calculus in a clear textbook style;
- connect symbolic, graphical, numerical, and computational viewpoints;
- include Python-based exploration throughout the course;
- prepare students for multivariable calculus, probability, statistics, optimization, machine learning, and applied mathematics;
- support both traditional teaching and self-paced learning.

## What is included

The repository includes:

- **28 Quarto chapters** in `chapters/`;
- **Python computer labs** in `labs/`;
- **interactive HTML pages** in `htmls/`;
- **chapter PDF resource links** through `pdfs/`;
- **appendices** for formulas, Python reference, proof techniques, and projects;
- **bibliography files** for references and further reading;
- **custom CSS** for the rendered website;
- **a structure-checking script** for project maintenance.

## Book structure

The book is organized into six mathematical parts, followed by course resources and appendices.

### Part I. Functions, Limits, and Local Change

1. Functions as Models: From Formulas to Data  
2. Limits and Continuity  
3. The Derivative as Local Change  
4. Differentiation Rules and Computational Differentiation  
5. Exponential, Logarithmic, and Trigonometric Functions  
6. Linear Approximation and Error  

### Part II. Shape, Inverses, Optimization, and Learning

7. Higher Derivatives, Shape, and Convexity  
8. Implicit Differentiation, Inverse Functions, and Related Rates  
9. Optimization in One Variable  
10. Newton's Method and Root-Finding  
11. Differential Calculus for Data and Learning  

### Part III. Antiderivatives, Definite Integrals, and Accumulation

12. Antiderivatives and Indefinite Integrals  
13. Riemann Sums and the Definite Integral  
14. The Fundamental Theorem of Calculus  
15. Numerical Integration  
16. Applications of Integration  

### Part IV. Probability, Improper Integrals, and Differential Equations

17. Probability Densities and Expected Value  
18. Techniques of Integration  
19. Improper Integrals and Tail Behavior  
20. First-Order Differential Equations  
21. Modeling with Differential Equations  

### Part V. Sequences, Series, and Computational Approximation

22. Sequences and Recursion  
23. Infinite Series  
24. Power Series  
25. Taylor Polynomials and Taylor Series  
26. Series Methods for Computation and AI  

### Part VI. Curves, Coordinates, and the Bridge to Several Variables

27. Parametric and Polar Curves  
28. From One Variable to Many Variables  

## Repository layout

```text
Book-CalculusSingle/
├── _quarto.yml                  # Quarto book configuration
├── index.qmd                    # landing page
├── introduction.qmd             # book introduction
├── roadmap.qmd                  # chapter roadmap with chapter, lab, HTML, and PDF links
├── labs-summary.qmd             # Python lab overview
├── htmls-summary.qmd            # interactive HTML overview
├── references.qmd               # references page
├── references.bib               # bibliography database
├── README.md                    # project README
├── requirements.txt             # Python packages for labs and chapter code
├── assets/
│   └── styles.css               # custom website styling
├── chapters/                    # 28 textbook chapters
├── labs/                        # chapter Python labs
├── htmls/                       # chapter interactive HTML pages
├── pdfs/                        # chapter PDF resources
├── appendices/                  # formulas, Python reference, proof techniques, projects
└── scripts/
    └── check_structure.py       # project structure check
```

## Quick start

### 1. Install Quarto

Install Quarto from the official Quarto website:

<https://quarto.org/docs/get-started/>

### 2. Clone the repository

```bash
git clone https://github.com/wanghemath/Book-CalculusSingle.git
cd Book-CalculusSingle
```

### 3. Install the Python environment

The chapter code and labs use standard scientific Python packages.

```bash
pip install -r requirements.txt
```

A typical environment includes NumPy, pandas, matplotlib, SymPy, and Jupyter.

### 4. Preview the book locally

```bash
quarto preview
```

### 5. Render the full book

```bash
quarto render
```

The rendered website is written to the `docs/` folder, which is suitable for GitHub Pages deployment.

## Rendering outputs

The main output is an HTML Quarto book.  The project also supports PDF rendering through the `pdf` format in `_quarto.yml`.

Useful commands:

```bash
quarto render --to html
quarto render --to pdf
```

For a single chapter or page:

```bash
quarto render chapters/chapter-01-functions-as-models.qmd
```

## Python labs

Each chapter has a corresponding notebook in `labs/`.  These labs are intended for independent study and classroom use.  They emphasize experimentation, visualization, numerical approximation, and computational modeling.

Notebook naming convention:

```text
labs/calculus-single-chapter-XX-lab.ipynb
```

where `XX` is the two-digit chapter number.

## Interactive HTML pages

Each chapter has a corresponding interactive HTML page in `htmls/`.  These pages are designed as lightweight web-based explorations that can accompany lectures, labs, or independent review.

HTML naming convention:

```text
htmls/calculus-single-chapter-XX-interactive.html
```

## Chapter PDFs

The roadmap includes links to chapter PDFs in the `pdfs/` directory.  The expected naming convention is:

```text
pdfs/chapter-XX-topic-slug.pdf
```

The `pdfs/*.pdf` files are included as Quarto resources so that they can be copied into the rendered website when available.

## Maintenance checks

Before committing major changes, run the project structure checker:

```bash
python scripts/check_structure.py
```

This verifies that the expected chapter, lab, and interactive HTML files are present.

## Writing conventions

For consistency across the Quarto book and Jupyter notebooks:

- use `$...$` for inline mathematics;
- use `$$...$$` for displayed mathematics;
- keep figure captions plain-text when possible;
- avoid hard dependencies beyond the packages listed in `requirements.txt`;
- prefer readable Python code suitable for students learning both calculus and computation.

## Suggested workflow for development

1. Edit the relevant `.qmd` chapter or resource page.
2. Run any Python code chunks locally or in Jupyter.
3. Preview the book with `quarto preview`.
4. Run `python scripts/check_structure.py`.
5. Render the book with `quarto render`.
6. Commit and push changes to GitHub.
7. Publish the `docs/` folder through GitHub Pages.

## Audience

This book is designed for students who want a strong foundation in calculus together with computational practice.  It is especially useful for students preparing for later work in:

- multivariable calculus;
- differential equations;
- probability and statistics;
- numerical methods;
- optimization;
- data science;
- machine learning;
- applied mathematics.

## License

Add a license before public release.  Suggested options include Creative Commons licenses for the textbook content and an open-source software license for code examples.

## Citation

If you use or adapt this project, cite the repository and the author:

```text
Wang, He. Single Variable Calculus in the Age of AI: Differential, Integral, and Series Methods with Python. GitHub repository, https://github.com/wanghemath/Book-CalculusSingle.
```

## Acknowledgment

This project draws on the long tradition of calculus teaching while emphasizing modern computational and data-centered applications.  The goal is to make calculus useful, visual, rigorous, and relevant for students learning mathematics in the age of AI.
