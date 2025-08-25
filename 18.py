# Merge two lists and remove duplicates

def merge_unique(list1, list2):
    merged = list1 + list2  # combine lists
    unique_list = []
    for item in merged:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

# Example
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
result = merge_unique(list1, list2)

print("Merged list without duplicates:", result)
