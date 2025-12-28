# Unordered List #
marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

print("Unordered list : ", marks)  

i = 1
while i < len(marks):
    j = i
    while j-1 > -1 and marks[j] < marks[j-1]:
        # if marks[j] < marks[j-1]:
        substitute = marks[j-1]
        marks[j-1] = marks[j]
        marks[j] = substitute
        j -= 1
    i += 1
    
print("Ordered list : ", marks)  