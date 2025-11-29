import MeCab
import unidic
import os

mecab = MeCab.Tagger()


# memosディレクトリを作成（存在しない場合のみ）
os.makedirs("nock30_results", exist_ok=True)

with open("data/sample.txt", "r") as f:
    lines = f.readlines()
    mecab_list = []
    for line in lines:
        result = mecab.parse(line)
        for row in result.splitlines():  

            if row == "EOS":  
                continue

            cols = row.split("\t")  

            if len(cols) < 2:  
                continue
            mecab_list.append(cols)
            # surface = cols[0]  
            # features = cols[1].split(",")  

            # if features[0] == "動詞": 
            #     print(features[6]) 
    cnt = 1
    for i,line in enumerate(mecab_list):
        if line[0] == 'の':
            if i !=0 and i < len(mecab_list):
                print(f"名詞句_{cnt}: {mecab_list[i-1][0]}{mecab_list[i][0]}{mecab_list[i+1][0]}")
                cnt+=1
                