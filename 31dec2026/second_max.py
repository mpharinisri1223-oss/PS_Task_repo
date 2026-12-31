nums = [18,34,86,90,99,100,45,87]

max_num = nums[0]
second_max = nums[1]

if second_max > max_num:
    max_num = second_max
    second_max = max_num

i = 2

while i < len(nums):
    if nums[i] > max_num:
        second_max = max_num
        max_num = nums[i]
    elif nums[i] > second_max:
        second_max = nums[i]

    i = i + 1

print(second_max)