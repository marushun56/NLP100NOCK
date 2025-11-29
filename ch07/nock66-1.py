from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction import DictVectorizer
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
import matplotlib.pyplot as plt
import joblib
import os

# 保存済みモデル・ベクトライザのパス
model_path = "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/logistic_model.joblib"
vectorizer_path = "/home/shunjimaru/myapp/nlp100nock/ch07/nock62_results/vectorizer.joblib"
dev_path = "/home/shunjimaru/myapp/nlp100nock/SST-2/dev.tsv"
save_img_path = "/home/shunjimaru/myapp/nlp100nock/ch07/nock66_results/confusion_matrix.png"

def make_bow_dict(text):
    sen_dict = {}
    cols = text.strip().split("\t")
    if len(cols) < 2:
        return None
    label = cols[-1]
    sen_dict["text"] = cols[0]
    sen_dict["label"] = int(label)
    feature = {}
    for word in cols[0].split():
        feature[word] = feature.get(word, 0) + 1
    sen_dict["feature"] = feature
    return sen_dict

def make_bow_dataset(path):
    with open(path, "r") as f:
        next(f)
        dataset = []
        for line in f:
            d = make_bow_dict(line)
            if d is not None:
                dataset.append(d)
    return dataset

# モデルとベクトライザをロード
clf = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

# devデータの読み込み
dev_data = make_bow_dataset(dev_path)
X_dev_dict = [d["feature"] for d in dev_data]
y_dev = [d["label"] for d in dev_data]
X_dev = vectorizer.transform(X_dev_dict)

# 予測
y_pred = clf.predict(X_dev)

# 混同行列の作成と保存
cm = confusion_matrix(y_dev, y_pred, labels=clf.classes_)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=clf.classes_)

os.makedirs(os.path.dirname(save_img_path), exist_ok=True)
disp.plot(cmap="Blues")
plt.title("Confusion Matrix (Dev Data)")
plt.savefig(save_img_path)
plt.close()
print(f"Confusion matrix image saved to: {save_img_path}")