import numpy as np
from gensim.models import KeyedVectors

# PyTorchの場合
import torch

# # TensorFlowの場合
# import tensorflow as tf

# # JAXの場合
# import jax.numpy as jnp

embedding_path = "/home/shunjimaru/myapp/GoogleNews-vectors-negative300.bin.gz"  # 埋め込みファイルパス
embedding_dim = 300  # 埋め込み次元数

#gensimでバイナリword2vecをロード
model = KeyedVectors.load_word2vec_format(embedding_path,binary=True)

# 語彙とベクトルを格納
token2id = {"<PAD>": 0}
id2token = {0: "<PAD>"}
vectors = [np.zeros(embedding_dim, dtype=np.float16)]  # 先頭はゼロベクトル

for token in model.index_to_key:
    idx = len(token2id)
    token2id[token] = idx
    id2token[idx] = token
    vectors.append(model[token])

embedding_matrix = np.stack(vectors)
print("embedding_matrix shape:", embedding_matrix.shape)
print("語彙数:", len(token2id))

# PyTorchテンソルに変換
embedding_tensor_torch = torch.tensor(embedding_matrix, dtype=torch.float16)
print("PyTorch tensor shape:", embedding_tensor_torch.shape)

# # TensorFlowテンソルに変換
# embedding_tensor_tf = tf.convert_to_tensor(embedding_matrix, dtype=tf.float16)
# print("TensorFlow tensor shape:", embedding_tensor_tf.shape)

# # JAXテンソルに変換
# embedding_tensor_jax = jnp.array(embedding_matrix, dtype=jnp.float16)
# print("JAX tensor shape:", embedding_tensor_jax.shape)