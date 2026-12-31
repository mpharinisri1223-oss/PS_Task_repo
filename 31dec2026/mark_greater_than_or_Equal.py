marks = [22,34,42,67,99,100]

result = []

for i in range(0,len(marks),+1):
    if marks[i] >= 40:
        result.append(marks[i])

print(result)