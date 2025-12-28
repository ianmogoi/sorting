# Unordered List #
marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

print("Length of the list : ", len(marks))

print("Unordered list : ", marks)

i = 0

while i < len(marks)-1:
    j = i
    while j < len(marks):
        if marks[j] < marks[i]:
            substitute = marks[i]
            marks[i] = marks[j]
            marks[j] = substitute 
        j += 1
    i += 1

print("Ordered list : ", marks)    

    