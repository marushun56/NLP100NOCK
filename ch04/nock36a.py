import json
import re
import os
import spacy
from collections import Counter

nlp = spacy.load('ja_ginza')
json_list = []
os.makedirs("nock36_results", exist_ok=True)

#マークアップを除去する関数
def remove_markup(text):
    # text = re.sub(r'\{\{基礎情報 国.*?\n(.*?)\n\}\}',r'\1',text)
    text = re.sub( r"'''+(.*?)'''+",r'\1',text)
    text = re.sub(r'\[\[(?:([^|\]]+?)\|)?([^\]]+?)\]\]',r'\2',text)
    text = re.sub(r'\{\{lang\|[^\|]+\|([^\}]+)\}\}',r'\1',text)
    text = re.sub(r'<ref[^>]*>.*?</ref>','',text)
    text = re.sub(r'<br\s*/?>','',text)
    text = re.sub(r'\{\{[^\}]+\}\}','',text)
    return text

with open('data/jawiki-country.json', 'r') as f:
    lines = f.readlines()
    for line in lines:
        json_list.append(json.loads(line))
word_counter = Counter()

for i in range(len(json_list)):
    UK_text = json_list[i]["text"]


    # pattern = r'\{\{基礎情報 国.*?\n(.*?)\n\}\}'
    # result = re.findall(pattern,UK_text,re.DOTALL)
    object_dict = dict(re.findall(r'^\|(.+?)\s*=\s*(.+?)(?:(?=\n\|)|(?=$))', UK_text, re.MULTILINE+re.DOTALL))
    clean_text = ""
    for v in object_dict.values():
        v  =  remove_markup(v) + "\n"
        clean_text += v
    doc = nlp(clean_text)


    for token in doc:
        if not token.is_punct and not token.is_stop and not token.is_space:  # 句読点やストップワードを除外
            word_counter[token.lemma_] += 1
    with open("nock36_results/full_result.txt","w") as out:
        for word, freq in word_counter.most_common(60):
            out.write(f"{word}: {freq}\n")