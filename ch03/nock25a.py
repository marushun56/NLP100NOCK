import json
import re
json_list = []
with open('jawiki-country.json', 'r') as f:
    lines = f.readlines()
    for line in lines:
        json_list.append(json.loads(line))

for i in range(len(json_list)):
      if json_list[i]["title"] == "イギリス":
        UK_text = json_list[i]["text"]
        break
with open('section_list.txt','w') as out:
    pattern = r'\{\{基礎情報 国.*?\n(.*?)\n\}\}'
    result = re.findall(pattern,UK_text,re.DOTALL)
    object_dict = dict(re.findall(r'^\|(.+?)\s*=\s*(.+?)(?:(?=\n\|)|(?=$))', result[0], re.MULTILINE+re.DOTALL))
    for k, v in object_dict.items():
        out.write(k + " : " + v + "\n")
    