marks = [43,1,3,64,23,2,5,2,62,12,39,56,76,7,8]

n = len(marks)
print("Unordered list : ", marks)

while n > 0:
    n -= 1
    for i in range(n):
        if marks[i+1] < marks[i]:
            marks[i+1], marks[i] = marks[i], marks[i+1]

print("Ordered list : ", marks)