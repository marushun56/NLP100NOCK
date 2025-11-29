with open('popular-names.txt','r') as f ,open('extractN.txt','w') as out:
    N = int(input("extract N line. Type N: "))
    lines = f.readlines()
    count = len(lines) - 1
    for i in reversed(range(N)):
        result = lines[count - i].replace('\n', '')
        print(result)