import random
with open('popular-names.txt','r') as f, open('shffle.txt','w') as out:
    lines=[]
    for line in f:
        lines.append(line)
    shuffle_list = []
    for i in range(len(lines)):
        shuffle_list.append(random.choice(lines))

    for line in shuffle_list:
        out.write(line)
    