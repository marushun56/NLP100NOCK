import MeCab
import unidic
import os

# MeCab Taggerオブジェクトを作成
mecab = MeCab.Tagger()

# memosディレクトリを作成（存在しない場合のみ）
os.makedirs("memos", exist_ok=True)

with open("sample.txt", "r") as f:
    lines = f.readlines()
    for i, text in enumerate(lines):
        result = mecab.parse(text)
        # 各行の結果を個別のファイルに保存
        with open(f"memos/result_{i + 1}.txt", "w") as memo_file:
            memo_file.write(result)