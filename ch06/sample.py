from gensim.models import KeyedVectors
model = KeyedVectors.load_word2vec_format("/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz", binary=True)

import pandas as pd

with open("/home/shunjimaru/myapp/nlp100nock/ch06/question-words.txt", "r") as f:
    lines = f.readlines()
    word1 = []
    word2 = []
    word3 = []
    word4 = []
    df = pd.DataFrame()
    for i, line in enumerate(lines, 1):
        if line[0]==":":
            if len(word1)!=0:
                df_temp = pd.DataFrame({"1st_word":word1, "2nd_word":word2,
                                  "3rd_word":word3, "True_word":word4})
                df_temp["Category"] = category.replace("\n", "").replace(":", "")
                df = pd.concat([df, df_temp])
                word1 = []
                word2 = []
                word3 = []
                word4 = []
            category = line
        else:
            word = line.split(" ")
            word1.append(word[0])
            word2.append(word[1])
            word3.append(word[2])
            word4.append(word[3].replace("\n", ""))
            if len(lines)==i:
                df_temp = pd.DataFrame({"1st_word":word1, "2nd_word":word2,
                                  "3rd_word":word3, "True_word":word4})
                df_temp["Category"] = category.replace("\n", "").replace(":", "")
                df = pd.concat([df, df_temp])

df = df.reset_index()
def CaculateWordVec(X):
    try:
        result = model.most_similar(positive=[X["2nd_word"], X["3rd_word"]],
                                    negative=[X["1st_word"]], topn=1)[0]
        return result[0], result[1]
    except KeyError as e:
        print(f"KeyError: {e}")
        return None, None

df[["Pred_word", "similarity"]] = df.apply(
    lambda row: pd.Series(CaculateWordVec(row)), axis=1
)
df = df.drop("index", axis=1)
df.to_csv("/home/shunjimaru/myapp/nlp100nock/ch06/Anology_example.csv")
