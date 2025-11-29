import spacy
import os
nlp = spacy.load('ja_ginza')

os.makedirs("demo_results", exist_ok=True)
with open ("data/sample.txt","r") as f,open("demo_results/result.txt","w") as out:
    lines = f.readlines()
    for text in lines:
        doc = nlp(text.strip('\n').strip("。").strip("、"))
        for sent in doc.sents:
            for token in sent:
                info = [
                    token.i,         # トークン番号
                    token.text,     # テキスト
                    token.lemma_,    # 基本形
                    token.pos_,      # 品詞
                    token.tag_,      # 品詞詳細
                    token.dep_,      #依存関係のラベル
                    token.head.i,
                    token.head.text
                ]
                out.write(f"{info}\n")