import MeCab
import unidic
import os

mecab = MeCab.Tagger()


# memosディレクトリを作成（存在しない場合のみ）
os.makedirs("nock30_results", exist_ok=True)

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
                print(features[6])  