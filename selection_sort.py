def selectionSort(items = []):
    i = 0

    while i < len(items)-1:
        j = i + 1
        while j < len(items):
            if items[j] < items[i]:
                items[i], items[j] = items[j], items[i]
            j += 1
        i += 1
    
    return items

# Unordered List #
marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

print("Unordered list : ", marks)

print("Ordered list : ", selectionSort(marks))

    