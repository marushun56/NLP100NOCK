import os
import spacy
import MeCab

# 日本語モデルをロード
nlp = spacy.load("ja_ginza")
mecab = MeCab.Tagger()
# memosディレクトリを作成（存在しない場合のみ）
os.makedirs("nock33_results", exist_ok=True)

with open("data/sample.txt", "r") as f:
    lines = f.readlines()
    for line in lines:
        result = mecab.parse(line)

        for row in result.splitlines():  

            if row == "EOS":  
                continue

            cols = row.split("\t")  

            if len(cols) < 2:  
                continue

            surface = cols[0]  
            features = cols[1].split(",")  

            if features[0] == "動詞": 
                print(surface)

# テキストを解析
doc = nlp("私は日本語を勉強しています。")

# 解析結果を表示
for token in doc:
    print(f"{token.text}\t{token.lemma_}\t{token.pos_}\t{token.dep_}")