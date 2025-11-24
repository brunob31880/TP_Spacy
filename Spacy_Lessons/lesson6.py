import spacy
import textacy

nlp = spacy.load('en_core_web_trf')  # or en_core_web_sm, en_core_web_lg
doc = nlp("A woman walked to the store.")
svos = textacy.extract.triples.subject_verb_object_triples(doc)

for svo in svos:
    print(svo)
