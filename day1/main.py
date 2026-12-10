with open("lots.txt", "r", encoding="utf-8") as file:
    content = file.read()
    listContent = sorted(content.split('\n'))
    print(len(listContent))
    my_dict = {}
    for c in listContent:
        if c in my_dict:
            my_dict[c] = my_dict[c] + 1
        else: 
            my_dict[c] = 0
    # print(my_dict)
    sorted_scores = dict(sorted(my_dict.items(), key=lambda item: item[1]))
    print(sorted_scores)

    # multiply up first 3, then multiply up last 3