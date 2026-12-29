nums = [1,2,3,4,5,6,7,3,2,1]
a = 3
b = 7

total = 0

for i in range (0,len(nums),+1):
    if a < i < b:
        total = total + i
print(total)