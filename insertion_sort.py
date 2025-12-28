def insertionSort( items = []):
    i = 1
    
    while i < len(items):
        j = i
        while j-1 > -1 and items[j] < items[j-1]:
            items[j-1], items[j] = items[j], items[j-1]
            j -= 1
        i += 1
        
    return items
    
# Unordered List #
marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

print("Unordered list : ", marks)  

print("Ordered list : ", insertionSort(marks))