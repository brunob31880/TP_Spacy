#!/bin/bash

# ─────────────────────────────────────────────────────────────
# 🔧 1. Crée un environnement virtuel
# ─────────────────────────────────────────────────────────────
python3 -m venv env

# ─────────────────────────────────────────────────────────────
# ⚙️ 2. Active l’environnement virtuel
# ─────────────────────────────────────────────────────────────
source env/bin/activate

# ─────────────────────────────────────────────────────────────
# 📦 3. Installe les dépendances depuis requirements.txt
# ─────────────────────────────────────────────────────────────
pip install --upgrade pip
pip install -r requirements.txt

# ─────────────────────────────────────────────────────────────
# 📡 4. Ajoute l’environnement comme kernel Jupyter
# ─────────────────────────────────────────────────────────────
python -m ipykernel install --user --name=env --display-name="Python (env)"

# ─────────────────────────────────────────────────────────────
# ✅ Fini !
# ─────────────────────────────────────────────────────────────
echo "✅ Environnement 'env' prêt avec toutes les dépendances et intégré à JupyterLab."
