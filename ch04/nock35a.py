import spacy
from spacy import displacy

# 日本語モデルをロード
nlp = spacy.load('ja_ginza')

# テキストを解析
text = "メロスは激怒した。"
doc = nlp(text)

# 係り受け木をHTML形式で保存
html = displacy.render(doc, style="dep", page=True)
with open("nock35_results/dependency_tree.html", "w", encoding="utf-8") as f:
    f.write(html)