import spacy
import os

# 日本語モデルをロード
nlp = spacy.load('ja_ginza')
os.makedirs("nock33_results", exist_ok=True)
# 入力文章
with open ("data/sample.txt","r") as f,open("nock33_results/result.txt","w") as out:
    lines = f.readlines()
    for text in lines:
        # 係り受け解析を実行
        doc = nlp(text)

        # 係り元と係り先をタブ区切り形式で出力
        for sent in doc.sents:
            for token in sent:
                out.write(f"{token.text}\t{token.head.text}\n")