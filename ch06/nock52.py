import gensim
import numpy as np
from gensim import models
# Google Newsの学習済みWord2Vecモデル（バイナリ形式）をロード
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"  # ファイル名はダウンロードしたものに合わせてください
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)

# "United States"（内部表現は"United_States"）のベクトルを取得・表示
vector1 = model["United_States"]
# results = model.most_similar()

# cos_sim(vector1,vector2)
for word, similarity in model.most_similar("United_States", topn=10):
    print(word, similarity)
