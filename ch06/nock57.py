import gensim
import pandas as pd
from sklearn.cluster import KMeans
import numpy as np

# モデルのロード
model_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"
model = gensim.models.KeyedVectors.load_word2vec_format(model_path, binary=True, limit=1000000)
country_file_path = "/home/shunjimaru/myapp/nlp100nock/ch06/country_names_modified.txt"

# 国名リスト
countries = []
with open(country_file_path, "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        # ヘッダー行をスキップ
        if i == 0:
            continue

        # 各行をカンマで分割し、2列目（英語の国名）を取得
        parts = line.strip().split(",")
        if len(parts) > 1:  # 2列目が存在する場合
            country = parts[1].strip().replace('"','').replace(" ", "_")  # 空白をアンダースコアに置き換え
            countries.append(country)

# 国名に対応する単語ベクトルを抽出
country_vector = []
country_name = []
not_found_countries = []  # モデルに存在しない国名を記録

for country in countries:
    if country in model.key_to_index:
        country_vector.append(model[country])
        country_name.append(country)
    else:
        not_found_countries.append(country)

# モデルに存在しない国名を表示
if not_found_countries:
    print("Words not found in model vocabulary:")
    print(not_found_countries)

# データが空でないか確認
if len(country_vector) == 0:
    raise ValueError("No valid country vectors found. Ensure the country names match the model vocabulary.")

# データを2次元配列に変換
country_vector = np.array(country_vector)

# k-meansクラスタリングの実行
k = 5  # クラスタ数
kmeans_model = KMeans(n_clusters=k, random_state=10)
kmeans_model.fit(country_vector)

# クラスタリング結果をデータフレームにまとめる
df = pd.DataFrame({"Country": country_name, "Cluster": kmeans_model.labels_})
print(df)

# クラスタごとに国名を表示
for cluster in range(k):
    print(f"\nCluster {cluster}:")
    print(df[df["Cluster"] == cluster]["Country"].tolist())



#クラスタPCAグラフの描画
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

pca = PCA(n_components=2)
reduced_vectors = pca.fit_transform(country_vector)

fig = plt.figure(figsize=(10, 8))
for cluster in range(k):
    cluster_points = reduced_vectors[kmeans_model.labels_ == cluster]
    plt.scatter(cluster_points[:, 0], cluster_points[:, 1], label=f"Cluster {cluster}")

for i, country in enumerate(country_name):
    plt.text(reduced_vectors[i, 0], reduced_vectors[i, 1], country, fontsize=8)

# グラフの設定
plt.title("K-means Clustering of Countries")
plt.xlabel("PCA Component 1")
plt.ylabel("PCA Component 2")
plt.legend()
plt.grid()
plt.show()
fig.savefig("/home/shunjimaru/myapp/nlp100nock/ch06/nock57_result.png")
