✅ Un **fichier `requirements.txt`** contenant toutes les dépendances :

* `numpy==1.26`
* `spacy`
* `gensim`
* `scikit-learn`
* `ipykernel`
* `sumy`
* `faiss-cpu`

Et un **script shell** (`setup_env.sh`) qui :

1. Crée l'environnement `env`
2. L'active
3. Installe les dépendances depuis `requirements.txt`
4. Ajoute l'environnement comme kernel Jupyter

---

### 📄 `requirements.txt`

```txt
numpy==1.26
spacy
gensim
scikit-learn
ipykernel
sumy
faiss-cpu
```

---

### ⚙️ `setup_env.sh`

```bash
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
```

---

### 📝 Utilisation

1. Crée les deux fichiers dans un dossier :

   * `requirements.txt`
   * `setup_env.sh`

2. Rends le script exécutable :

   ```bash
   chmod +x setup_env.sh
   ```

3. Lance-le :

   ```bash
   ./setup_env.sh
   ```

