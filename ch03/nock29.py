import json
import re
import requests
json_list = []
with open('jawiki-country.json', 'r') as f:
    lines = f.readlines()
    for line in lines:
        json_list.append(json.loads(line))

for i in range(len(json_list)):
      if json_list[i]["title"] == "イギリス":
        UK_text = json_list[i]["text"]
        break
# with open('nock29_result.txt','w') as out:
pattern = r'\{\{基礎情報 国.*?\n(.*?)\n\}\}'
result = re.findall(pattern,UK_text,re.DOTALL)
pattern2 = r"'''+(.*?)'''+"
pattern3 = r'\[\[(?:([^|\]]+?)\|)?([^\]]+?)\]\]'
pattern4 = r'\{\{lang\|[^\|]+\|([^\}]+)\}\}'
pattern5 = r'<ref[^>]*>.*?</ref>'
pattern6 = r'<br\s*/?>'
pattern7 = r'\{\{[^\}]+\}\}'
object_dict = dict(re.findall(r'^\|(.+?)\s*=\s*(.+?)(?:(?=\n\|)|(?=$))', result[0], re.MULTILINE+re.DOTALL))

for k, v in object_dict.items():
    v = re.sub(pattern2, r'\1', v)
    v = re.sub(pattern3, r'\2', v)
    v = re.sub(pattern4, r'\1', v)
    v = re.sub(pattern5, '', v)
    v = re.sub(pattern6, '', v)
    v = re.sub(pattern7, '', v)
    object_dict[k] = v

S = requests.Session()

URL = "https://en.wikipedia.org/w/api.php"
image_name = object_dict["国旗画像"]
if not image_name.startswith("File:"):
            image_name = "File:" + image_name  # ファイル名を補完

PARAMS = {
    "action": "query",
    "format": "json",
    "prop": "imageinfo",
    "titles": image_name,
    "iiprop": "url",
}
R = S.get(url=URL, params=PARAMS)
DATA = R.json()

PAGES = DATA["query"]["pages"]

# for k, v in PAGES.items():
#     print(v["title"] + " is uploaded by User:" + v["imageinfo"][0]["user"])

#   # out.write(k + " : " + v + "\n")
for k, v in PAGES.items():
    if "imageinfo" in v:
        image_url = v["imageinfo"][0]["url"]  # URL を取得
        print(f"Image URL: {image_url}")
    else:
        print(f"Error: 'imageinfo' not found for {v['title']}")