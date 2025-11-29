import gensim
import numpy as np
# Google Newsの学習済みWord2Vecモデル（バイナリ形式）をロード
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"  # ファイル名はダウンロードしたものに合わせてください
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)
def cos_sim(v1, v2):
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

# "United States"（内部表現は"United_States"）のベクトルを取得・表示
vector = model["United_States"]

print(vector)