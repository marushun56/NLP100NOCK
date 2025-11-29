with open('popular-names.txt','r') as f:
    dif_cnt = 0
    name_dict = {}
    for line in f:
        first_word = line.split()[0]
        if first_word not in name_dict:
            name_dict[first_word] =0
    print(sorted(name_dict))

