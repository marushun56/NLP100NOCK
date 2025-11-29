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




# ロジスティック回帰モデルで学習
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)



# 検証データで予測
y_pred = clf.predict(X_dev)

# 学習データで予測
y_train_pred = clf.predict(X_train)

# 学習データの評価
print("【学習データ】")
print("正解率:", accuracy_score(y_train, y_train_pred))
print("適合率:", precision_score(y_train, y_train_pred))
print("再現率:", recall_score(y_train, y_train_pred))
print("F1スコア:", f1_score(y_train, y_train_pred))

# 検証データの評価
print("【検証データ】")
print("正解率:", accuracy_score(y_dev, y_pred))
print("適合率:", precision_score(y_dev, y_pred))
print("再現率:", recall_score(y_dev, y_pred))
print("F1スコア:", f1_score(y_dev, y_pred))



# # 混同行列の作成
# cm = confusion_matrix(y_dev, y_pred, labels=clf.classes_)
# disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=clf.classes_)

# # 混同行列の表示
# disp.plot(cmap="Blues")
# plt.title("Confusion Matrix (Dev Data)")
# plt.show()

