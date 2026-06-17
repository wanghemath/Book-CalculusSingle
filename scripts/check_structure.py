from pathlib import Path

root = Path(__file__).resolve().parents[1]
expected = [
    root / "_quarto.yml",
    root / "index.qmd",
    root / "introduction.qmd",
    root / "roadmap.qmd",
    root / "labs-summary.qmd",
    root / "htmls-summary.qmd",
    root / "references.bib",
]
expected += sorted((root / "chapters").glob("chapter-*.qmd"))
missing = [p for p in expected if not p.exists()]
print(f"Chapter files: {len(list((root / 'chapters').glob('chapter-*.qmd')))}")
print(f"Lab notebooks: {len(list((root / 'labs').glob('*.ipynb')))}")
print(f"HTML pages: {len(list((root / 'htmls').glob('*.html')))}")
if missing:
    print("Missing files:")
    for p in missing:
        print(" -", p)
    raise SystemExit(1)
print("Structure check passed.")
