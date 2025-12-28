
def bubbleSort(items = []):
    n = len(items)
    
    while n > 0:
        n -= 1
        for i in range(n):
            if items[i+1] < items[i]:
                items[i+1], items[i] = items[i], items[i+1]
                
    return items

marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

print("Unordered list : ", marks)
print("Ordered list : ", bubbleSort(marks))
