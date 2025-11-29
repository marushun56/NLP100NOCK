with open('col1.txt', 'r') as c1, \
     open('col2.txt', 'r') as c2, \
     open('merged.txt', 'w') as out:

    for line1, line2 in zip(c1, c2):
        out.write(line1.strip() + '\n' + line2.strip() + '\n')
