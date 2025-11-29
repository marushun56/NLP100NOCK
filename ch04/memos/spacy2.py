import spacy

nlp = spacy.load('ja_ginza')
doc = nlp('銀座でランチをご一緒しましょう。')

for token in doc:
    print(token.text, # テキスト
        token.lemma_, # レンマ
        token.pos_, # 品詞
        token.tag_, # 品詞詳細
        token.dep_, # 構文従属関係
        token.shape_, # 正書法の特徴(x:文字,d:数値)
        token.is_alpha, # 文字かどうか
        token.is_stop) # ストップリストの一部かどうか