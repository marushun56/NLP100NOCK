with open('popular-names.txt','r') as f ,open('extractN.txt','w') as out:
    N = int(input("extract N line. Type N: "))
    cnt = 0
    for line in f:
        if cnt == N-1:
            out.write(line.replace('\t',' '))
        cnt+=1
