import spacy
import streamlit as st
# Rétrocompatibilité pour spacy-streamlit : experimental_rerun renommé en rerun
if not hasattr(st, 'experimental_rerun') and hasattr(st, 'rerun'):
    st.experimental_rerun = st.rerun

import spacy_streamlit

# Prefer GPU si disponible
spacy.prefer_gpu()

# 1. Définition des modèles spaCy à charger
models = ["fr_dep_news_trf"]  # modèle transformer avec parser mais sans NER

# 2. Texte par défaut à analyser
default_text = "Demain je travaille à la maison."

# 3. Choix explicite des modes de visualisation compatibles
#    'token' pour tokenisation et POS, 'dep' pour dépendances syntaxiques
visualizers = ["token", "dep"]

# 4. Lancer l'interface spacy-streamlit avec uniquement les visualizers choisis
spacy_streamlit.visualize(
    models,
    default_text,
    visualizers=visualizers
)
