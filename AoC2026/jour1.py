




with open("dataj1.txt", "r") as file:

    
    data = file.readlines()
    content = [int(line.strip()) for line in data]

    unique_numbers = set(content)
    count_unique_occurrences = {num: content.count(num) for num in unique_numbers}
    three_top_Occurrences = sorted(count_unique_occurrences.items(), key=lambda x: x[1], reverse=True)[:3]
    product_tree_top_occurrences = 1
    for num, count in three_top_Occurrences:
        product_tree_top_occurrences *= num
    
    three_less_Occurrences = sorted(count_unique_occurrences.items(), key=lambda x: x[1], reverse=False)[:3]
    product_three_less_occurrences = 1
    for num, count in three_less_Occurrences:
        product_three_less_occurrences *= num


    print(product_tree_top_occurrences)
    print(product_three_less_occurrences)
    print(sorted(count_unique_occurrences.items(), key=lambda x: x[1], reverse=True)[:3])