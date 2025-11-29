import json
import os
train_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/train.tsv"
dev_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/dev.tsv"

def make_bow_dict(text):
    # text  = "it 's a charming and often affecting journey . 	1"
    sen_dict={}
    cols = text.strip().split("\t")
    if len(cols)<2:
        print("list index error")
    label = cols[-1]
    sen_dict["text"] = cols[0]
    sen_dict["label"] = int(label)
    feature = {}
    for word in cols[0].split():
        feature[word] = feature.get(word,0) + 1
    sen_dict["feature"] = feature
    return sen_dict

def make_bow_dataset(path):
    with open(path,"r") as f:
        next(f)
        dataset = []
        for line in f:
            dataset.append(make_bow_dict(line))
    return dataset

train_data = make_bow_dataset(train_path)
dev_data = make_bow_dataset(dev_path)

def make_file(dataset, path):
    with open(path, "w") as out:
        for d in dataset:
            out.write(json.dumps(d, ensure_ascii=False) + "\n")

os.makedirs("/home/shunjimaru/myapp/nlp100nock/ch07/nock61_results", exist_ok=True)
make_file(train_data,"/home/shunjimaru/myapp/nlp100nock/ch07/nock61_results/train_vecs.txt")
make_file(dev_data,"/home/shunjimaru/myapp/nlp100nock/ch07/nock61_results/dev_vecs.txt")