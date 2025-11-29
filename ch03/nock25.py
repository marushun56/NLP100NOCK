import json
import re
text_list = []
with open('jawiki-country.json', 'r') as f:
    lines = f.readlines()
    for line in lines:
        text_list.append(json.loads(line))

for i in range(len(text_list)):
    if text_list[i]['title']=="イギリス":
        UK_text = str(text_list[i])
        break
with open('template_list.txt','w') as out:
    pattern = r'\{\{(.+?)\}\}'
    result = re.findall(pattern,UK_text)
    tmp_text = ""
    for line in result:
        if line == "0":
            continue
        tmp_text += line + "\n"
    out.write(tmp_text)