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
pattern = r'(={2,4}.*?={2,4})'
result = re.findall(pattern,UK_text,re.MULTILINE)
section = {}
for line in result:
    level = 0
    level = int(line.count("=") / 2 -1)
    section[line.replace("=",'')] = level
with open("section_structure.txt",'w')as out:
    for name, level in section.items():
        out.write(f"レベル{level}: {name}\n")


   

