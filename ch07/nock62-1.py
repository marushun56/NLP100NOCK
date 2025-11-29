from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction import DictVectorizer
import json
import os
import joblib

# import pandas as pd
# import matplotlib.pyplot as plt
# import numpy as np

train_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/train.tsv"
dev_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/dev.tsv"

def make_bow_dict(text):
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

def extract_features_and_labels(dataset):
    X = [d["feature"] for d in dataset]
    Y = [d["label"] for d in dataset]
    return X,Y

X_train_dict, y_train = extract_features_and_labels(train_data)
X_dev_dict, y_dev = extract_features_and_labels(dev_data)

# DictVectorizerでBoW辞書を数値ベクトルに変換
vectorizer = DictVectorizer(sparse=False)
X_train = vectorizer.fit_transform(X_train_dict)
X_dev = vectorizer.transform(X_dev_dict)

# ロジスティック回帰モデルで学習
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)

# # 学習データの最初の事例を目視確認
# print(train_data[0])
# print(X_train[0])

def save_dataset(dataset, path):
    with open(path, "w", encoding="utf-8") as f:
        for d in dataset:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")

# 保存先ディレクトリがなければ作成
os.makedirs("/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results", exist_ok=True)

# 学習データ・検証データを保存
save_dataset(train_data, "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/train_data.jsonl")
save_dataset(dev_data, "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/dev_data.jsonl")

# モデルの保存
joblib.dump(clf, "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/logistic_model.joblib")

# DictVectorizerも同様に保存しておくと便利です
joblib.dump(vectorizer, "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/vectorizer.joblib")
