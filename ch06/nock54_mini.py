import gensim
import requests

url = "http://download.tensorflow.org/data/questions-words.txt"
response = requests.get(url)
response.raise_for_status()
# lines = ""
lines = response.text.splitlines()
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"  # ファイル名はダウンロードしたものに合わせてください
# model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)
# 必要な単語を収集
required_words = set()
for line in lines:
    if not line.startswith(":") and line.strip():
        word_list = line.split()
        required_words.update(word_list)

# 必要な単語のみをロード
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True, limit=1000000)
filtered_vectors = {word: model[word] for word in required_words if word in model.key_to_index}
write_flag  = False
with open("/home/shunjimaru/myapp/nlp100nock/ch06/vector_similar_data_mini.txt","w") as out:

    for line in lines:
        if line.startswith(":"):
            # ブロック名が "capital-common-countries" ならフラグON
            write_flag = (line.strip() == ": capital-common-countries")
            continue
        if not write_flag or not line.strip():
            continue
        word_list = line.split()
            # print(word_list[1])
        vec1 = model[word_list[0]]
        vec2 = model[word_list[1]]
        vec3 = model[word_list[2]]
        vec_ans = vec2 - vec1 + vec3
        result = model.similar_by_vector(vec_ans, topn=1)
        out.write(f"{word_list[0]} | {word_list[1]} | {word_list[2]}|{word_list[3]}|...")
        out.write(f"|{result[0][0]}, {result[0][1]:.4f}|")
        if result[0][0] == word_list[3]:
            out.write("  CORRECT!!!")
        else:
            out.write("  WRONG🥲")
        out.write("\n")

