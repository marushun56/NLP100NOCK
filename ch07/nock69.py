from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction import DictVectorizer
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

train_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/train.tsv"
dev_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/dev.tsv"
test_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/test.tsv"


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


def extract_features_and_labels(dataset):
    X = [d["feature"] for d in dataset]
    Y = [d["label"] for d in dataset]
    return X,Y

def predict_sentence(text, clf, vectorizer):
    # BoW特徴量を作成
    feature = {}
    for word in text.split():
        feature[word] = feature.get(word, 0) + 1
    # ベクトル化
    X = vectorizer.transform([feature])
    # 予測
    pred = clf.predict(X)[0]
    prob = clf.predict_proba(X)[0]
    return pred, prob


train_data = make_bow_dataset(train_path)
dev_data = make_bow_dataset(dev_path)


X_train_dict, y_train = extract_features_and_labels(train_data)
X_dev_dict, y_dev = extract_features_and_labels(dev_data)

# DictVectorizerでBoW辞書を数値ベクトルに変換
vectorizer = DictVectorizer(sparse=False)
X_train = vectorizer.fit_transform(X_train_dict)
X_dev = vectorizer.transform(X_dev_dict)

C_list = np.logspace(-4, 2, 20)  # 0.0001～100まで20点対数スケール
dev_accuracies = []

for C in C_list:
    clf = LogisticRegression(max_iter=1000, C=C)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_dev)
    acc = accuracy_score(y_dev, y_pred)
    dev_accuracies.append(acc)

plt.figure()
plt.plot(C_list, dev_accuracies, marker='o')
plt.xscale('log')
plt.xlabel('正則化パラメータC')
plt.ylabel('検証データ正解率')
plt.title('正則化パラメータと検証データ正解率')
plt.grid(True)
plt.show()
