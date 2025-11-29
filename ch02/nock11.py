with open('popular-names.txt','r') as f ,open('replaced.txt','w') as out:
    for line in f:
        out.write(line.replace('\t',' '))