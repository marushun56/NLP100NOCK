import spacy

nlp = spacy.load('ja_ginza')
doc = nlp('銀座でランチをご一緒しましょう。')

for token in doc:
    print(token.text, token.pos_, token.dep_)