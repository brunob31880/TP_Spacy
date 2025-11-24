#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
lesson2.py

Analyse un texte français avec spaCy et affiche :
 1. Les attributs de chaque token dans la console.
 2. Les mêmes attributs via displaCy dans un navigateur web.
"""

import spacy
from spacy import displacy
import webbrowser
import tempfile
import os

# 1. Charger le modèle de langue française « medium »
nlp = spacy.load("fr_core_news_md")

# 2. Texte à analyser
text = "Demain je travaille à la maison."

# 3. Traiter le texte
doc = nlp(text)

# 4. Affichage console
print("Token\tIdx\tLemma\tPunct\tSpace\tShape\tPOS\tTag\tEntType")
for token in doc:
    print(
        f"{token.text}\t"
        f"{token.idx}\t"
        f"{token.lemma_}\t"
        f"{token.is_punct}\t"
        f"{token.is_space}\t"
        f"{token.shape_}\t"
        f"{token.pos_}\t"
        f"{token.tag_}\t"
        f"{token.ent_type_}"
    )

# 5. Visualisation avec displaCy
# Génère un rendu des dépendances syntaxiques dans un fichier HTML et l'ouvre dans le navigateur
options = {
    "compact": True,
    "bg": "#f8f9fa",
    "color": "#333333",
    "font": "Source Sans Pro"
}
# Générer le HTML
html = displacy.render(doc, style="dep", options=options)

# Écrire dans un fichier temporaire
with tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8") as tmp:
    tmp.write(html)
    tmp_path = tmp.name

# Ouvrir automatiquement dans le navigateur par défaut
webbrowser.open(f"file://{os.path.abspath(tmp_path)}")

print(f"Visualisation displaCy générée et ouverte : {tmp_path}")
