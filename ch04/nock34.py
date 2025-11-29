import spacy
import os
nlp = spacy.load('ja_ginza')

os.makedirs("nock34_results", exist_ok=True)
with open ("data/sample.txt","r") as f,open("nock34_results/result.txt","w") as out:
    lines = f.readlines()
    for text in lines:
        doc = nlp(text.strip('\n').strip("。").strip("、"))
        for sent in doc.sents:
            for token in sent:
                if token.text == "メロス" and token.dep_ == "nsubj":
                    out.write(f"主語: {token.text}  -->  述語: {token.head.text}\n")