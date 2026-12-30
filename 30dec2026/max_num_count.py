nums = [10, 20, 30, 20, 30, 40, 40, 40]

max_num = max(nums)
count = 0

for i in range(0,len(nums),+1):
    if nums[i] == max_num:
        count = count + 1

print(max_num)
print(count)