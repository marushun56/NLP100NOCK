import json

with open('jawiki-country.json', 'r') as f,open('england-try.txt','w') as out:
    json_list = [json.loads(line) for line in f]
    for i in range(len(json_list)):
      if json_list[i]["title"] == "イギリス":
        UK_text = json_list[i]["text"]
        out.write(UK_text)