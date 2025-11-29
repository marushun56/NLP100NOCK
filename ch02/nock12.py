with open('popular-names.txt','r') as f ,open('col1.txt','w') as out_col1,open('col2.txt','w') as out_col2:
    line = f.readline()
    out_col1.write(line)
    line = f.readline()
    out_col2.write(line)
    