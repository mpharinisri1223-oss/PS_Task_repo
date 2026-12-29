nums = [90, 80, 70, 60, 50, 40, 30, 20, 10]
target = int(input("Enter the target number:"))

low = 0
high = len(nums) - 1
count = 0

while low <= high:
    mid = (low + high) // 2
    count = count + 1
    if nums[mid] == target:
        break
    elif nums[mid] > target:
        low = mid + 1
    else:
        high = mid - 1
print(count)