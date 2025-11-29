import requests

url = "http://download.tensorflow.org/data/questions-words.txt"
response = requests.get(url)
response.raise_for_status()

lines = response.text.splitlines()

with open("data_sample2.txt","w") as out:
    cnt= 0
    for line in lines[1:]:
        if cnt == 10:
            break
        out.write(line + "\n")
        cnt +=1