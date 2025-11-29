import spacy
from spacy import displacy

nlp = spacy.load('ja_ginza')
doc = nlp('銀座でランチをご一緒しましょう。')
options = {"compact": True, "color": "blue"}
displacy.serve(doc, style="dep", options=options)
