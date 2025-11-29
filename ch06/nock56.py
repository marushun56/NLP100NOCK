import gensim
import zipfile
import csv
import io
from scipy.stats import spearmanr
# モデルのロード
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)

file_path = "/home/shunjimaru/myapp/nlp100nock/wordsim353.zip"

data=[]

with zipfile.ZipFile(file_path, 'r') as zip_ref:
    file_list = zip_ref.namelist()
    # print("Filenames in Zip: ", file_list)
    if "combined.csv" in file_list:
        with zip_ref.open("combined.csv", "r") as csv_file:
                # バイナリストリームをテキストストリームに変換
                text_file = io.TextIOWrapper(csv_file, encoding="utf-8")
                datalines = csv.reader(text_file)
                for line in datalines:
                    # print(line)  # 各行を表示
                    data.append(line)  # データをリストに追加
    else:
        print("combined.csv not found in the ZIP file.")
data=data[1:]
model_scores = []
human_scores = []
for row in data:
    word1, word2, human_score = row[0], row[1], float(row[2])
    try:
        model_score = model.similarity(word1, word2)
        model_scores.append(model_score)
        human_scores.append(human_score)
    except KeyError as e:
        print(f"Word not found in model vocabulary: {e}")

# スピアマン相関係数を計算
correlation, _ = spearmanr(human_scores, model_scores)
print(f"Spearman Correlation: {correlation:.4f}")