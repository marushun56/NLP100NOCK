with open('popular-names.txt','r') as f,open('sort-third.txt','w') as out:
    name_list = []
    num_list = []
    for line in f:
        name_list.append(line)
    sorted_list = sorted(name_list,key= lambda x:int(x.split()[2]), reverse=True)

    out.writelines(sorted_list)

