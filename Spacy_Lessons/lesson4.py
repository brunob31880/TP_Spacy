import spacy_streamlit
import streamlit as st
# Rétrocompatibilité pour spacy-streamlit : experimental_rerun renommé en rerun
if not hasattr(st, 'experimental_rerun') and hasattr(st, 'rerun'):
    st.experimental_rerun = st.rerun



models = ["en_core_web_sm", "en_core_web_md"]
default_text = "Sundar Pichai is the CEO of Google."
spacy_streamlit.visualize(models, default_text)
