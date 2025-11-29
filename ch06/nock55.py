import gensim
import requests

url = "http://download.tensorflow.org/data/questions-words.txt"
response = requests.get(url)
response.raise_for_status()
# lines = ""
lines = response.text.splitlines()
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"  # ファイル名はダウンロードしたものに合わせてください
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True)
write_flag  = False
with open("similar_data.txt","w") as out:
    cnt = 0.0
    total = 0.0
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
        total +=1.0
        if result[0][0] == word_list[3]:
            cnt += 1.0
        out.write(f"{result[0][0]}|{word_list[3]}\n")
    print(cnt/total*100)

