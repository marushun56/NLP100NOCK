with open('popular-names.txt','r') as f ,open('extract_column.txt','w') as out:
    N = 10
    cnt = 0
    for line in f:
        words =line.split()
        if cnt <= N-1:
            out.write(words[0] + '\n')
        cnt+=1
