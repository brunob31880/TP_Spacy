#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
lesson2.py

Analyse un texte français avec spaCy et affiche :
 1. Les attributs de chaque token dans la console.
 2. Les mêmes attributs dans une interface graphique Tkinter,
    avec des bulles d'aide (tooltips) sur chaque attribut.
"""

import spacy
import tkinter as tk
from tkinter import ttk

# Classe utilitaire pour afficher un tooltip
class ToolTip:
    def __init__(self, widget, text=""):
        self.widget = widget
        self.text = text
        self.tipwindow = None

    def showtip(self, text):
        "Affiche la bulle d'aide avec le texte donné"
        if self.tipwindow or not text:
            return
        # Positionner la fenêtre près du curseur
        x = self.widget.winfo_pointerx() + 10
        y = self.widget.winfo_pointery() + 10
        # Création de la fenêtre flottante
        self.tipwindow = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            tw,
            text=text,
            justify=tk.LEFT,
            background="#ffffe0",
            relief=tk.SOLID,
            borderwidth=1,
            font=("Arial", 10)
        )
        label.pack(ipadx=1)

    def hidetip(self):
        "Cache la bulle d'aide"
        if self.tipwindow:
            self.tipwindow.destroy()
            self.tipwindow = None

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

# 5. Création de la fenêtre principale Tkinter
root = tk.Tk()
root.title("Attributs des tokens")

# 6. Afficher le texte analysé en en-tête
header = ttk.Label(root, text=f"Phrase analysée : « {text} »", font=("Arial", 14, "bold"))
header.pack(pady=10)

# 7. Configuration du tableau (Treeview)
cols = ("Token", "Idx", "Lemma", "Punct", "Space", "Shape", "POS", "Tag", "EntType")
tree = ttk.Treeview(root, columns=cols, show="headings", height=len(doc))

for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=100, anchor="center")

tree.pack(padx=10, pady=10, fill="both", expand=True)

# 8. Dictionnaire de descriptions pour les tooltips
descriptions = {
    'Token': 'Texte original du token',
    'Idx': 'Position du premier caractère dans le texte',
    'Lemma': 'Forme canonique du mot',
    'Punct': 'True si signe de ponctuation',
    'Space': 'True si espace ou saut de ligne',
    'Shape': 'Motif de forme (ex: Xxxxx pour Demain)',
    'POS': 'Catégorie grammaticole (coarse-grained)',
    'Tag': 'Catégorie grammaticole (fine-grained)',
    'EntType': 'Type d’entité nommée (vide si non reconnu)'
}

# 9. Insérer les données dans le tableau
for token in doc:
    tree.insert(
        "", "end",
        values=(
            token.text,
            token.idx,
            token.lemma_,
            str(token.is_punct),
            str(token.is_space),
            token.shape_,
            token.pos_,
            token.tag_,
            token.ent_type_,
        )
    )

# 10. Gestion des tooltips sur survol des cellules
tooltip = ToolTip(tree)

def on_motion(event):
    region = tree.identify_region(event.x, event.y)
    if region == 'cell':
        col = tree.identify_column(event.x)
        item = tree.identify_row(event.y)
        if col and item:
            col_index = int(col.replace('#','')) - 1
            col_name = cols[col_index]
            cell_value = tree.set(item, col_name)
            tip_text = f"{col_name}: {descriptions[col_name]}\nValeur: {cell_value}"
            tooltip.showtip(tip_text)
            return
    tooltip.hidetip()

tree.bind('<Motion>', on_motion)
root.bind('<Leave>', lambda e: tooltip.hidetip())

# 11. Lancement de la boucle Tkinter
root.mainloop()
