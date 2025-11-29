import gensim
import requests

# データの取得
url = "http://download.tensorflow.org/data/questions-words.txt"
response = requests.get(url)
response.raise_for_status()
lines = response.text.splitlines()

# モデルのロード
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)

# 結果の書き込みと正解率の計算
semantic_correct = 0.0
semantic_total = 0.0
syntactic_correct = 0.0
syntactic_total = 0.0
write_flag = False

for line in lines:
    if line.startswith(":"):
        # セクションの切り替え
        section = line.strip()
        write_flag = True  # 全セクションを処理する場合は常にTrue
        continue
    if not write_flag or not line.strip():
        continue

    word_list = line.split()
# 単語がモデルに存在するか確認
    if all(word in model.key_to_index for word in word_list[:3]):
        vec1 = model[word_list[0]]
        vec2 = model[word_list[1]]
        vec3 = model[word_list[2]]
        vec_ans = vec2 - vec1 + vec3
        result = model.similar_by_vector(vec_ans, topn=1)

        # 正解率の計算
        if section.startswith(": gram"):
            syntactic_total += 1
            if result[0][0] == word_list[3]:
                syntactic_correct += 1
        else:
            semantic_total += 1
            if result[0][0] == word_list[3]:
                semantic_correct += 1
    else:
        print(f"Skipping line due to missing words: {word_list}")


# 正解率の出力
print(f"Semantic Accuracy: {semantic_correct / semantic_total * 100:.2f}%")
print(f"Syntactic Accuracy: {syntactic_correct / syntactic_total * 100:.2f}%")