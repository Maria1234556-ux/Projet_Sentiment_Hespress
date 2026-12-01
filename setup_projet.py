from pathlib import Path

racine = Path(".")  # dossier courant = votre dépôt

dossiers = [
    "data/raw/geo",
    "data/processed",
    "data/annotated",
    "notebooks",
    "src/scraping",
    "src/preprocessing",
    "src/models",
    "src/geoparsing",
    "app/pages",
    "report",
]

fichiers = {
    ".gitignore": "__pycache__/\n*.pyc\n.env\n.venv/\n.ipynb_checkpoints/\ndata/raw/*\n!data/raw/geo/\n*.pt\n*.bin\n",
    "requirements.txt": "pandas\nrequests\nbeautifulsoup4\nscikit-learn\nstreamlit\ngeopandas\nfolium\nshap\n",
    "data/annotated/guide_annotation.md": "# Guide d'annotation\n",
    "src/__init__.py": "",
    "app/app.py": "import streamlit as st\n\nst.title('Sentiment par region')\n",
}

for d in dossiers:
    (racine / d).mkdir(parents=True, exist_ok=True)
    (racine / d / ".gitkeep").touch()

for nom, contenu in fichiers.items():
    chemin = racine / nom
    if not chemin.exists():
        chemin.write_text(contenu, encoding="utf-8")

print("Arborescence créée.")