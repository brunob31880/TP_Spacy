#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Ce script utilise spaCy pour analyser un texte français et afficher
# plusieurs attributs pour chaque token (mot ou ponctuation).

# 1. Importer la bibliothèque spaCy
import spacy  # spaCy est une librairie de traitement automatique du langage naturel (NLP)

# 2. Charger le modèle de langue française « medium »
#    - fr_core_news_md inclut :  
#       • vecteurs de mots  
#       • étiquetage morpho-syntaxique (POS tagging)  
#       • analyse de dépendances  
#       • reconnaissance d’entités nommées  
nlp = spacy.load("fr_core_news_md")

# 3. Définir la phrase à analyser
text = "Demain je travaille à la maison."

# 4. Traiter le texte avec le pipeline spaCy pour obtenir un objet Doc
#    - Le pipeline exécute successivement :  
#       tokenisation → mise en minuscules → segmentation → POS tagging → parsing → NER
doc = nlp(text)

# 5. Parcourir chaque token (unités de texte : mots, ponctuations, espaces, etc.)
for token in doc:
    # 6. Afficher les attributs clés de chaque token, séparés par des tabulations (\t)
    #    token.text       : texte original du token
    #    token.idx        : position (offset) du premier caractère du token dans la chaîne d’origine
    #    token.lemma_     : forme canonique (lemme) du token
    #    token.is_punct   : True si c’est un signe de ponctuation
    #    token.is_space   : True si c’est un espace ou saut de ligne
    #    token.shape_     : motif orthographique (ex. ‘Xxxxx’ pour ‘Demain’)
    #    token.pos_       : étiquette coarse-grained POS (ex. ‘VERB’, ‘NOUN’)
    #    token.tag_       : étiquette fine-grained POS (plus détaillée)
    #    token.ent_type_  : type d’entité nommée (ex. ‘PER’, ‘LOC’), vide si non applicable
    print(
        f"{token.text}\t"     # 6.1 Texte du token
        f"{token.idx}\t"      # 6.2 Offset dans la chaîne
        f"{token.lemma_}\t"   # 6.3 Lemme
        f"{token.is_punct}\t" # 6.4 Est-ce de la ponctuation ?
        f"{token.is_space}\t" # 6.5 Est-ce un espace/blanc ?
        f"{token.shape_}\t"   # 6.6 Motif de forme
        f"{token.pos_}\t"     # 6.7 POS coarse
        f"{token.tag_}\t"     # 6.8 POS fine
        f"{token.ent_type_}"  # 6.9 Entité nommée
    )
