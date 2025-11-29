with open('popular-names.txt','r') as f:
    dif_cnt = 0
    name_dict = {}
    for line in f:
        first_word = line.split()[0]
        if first_word not in name_dict:
            name_dict[first_word] = 0
        else:
            name_dict[first_word] +=1
    sorted_dict = sorted(name_dict.items() , key=lambda x: x[1], reverse=True)
print(sorted_dict)