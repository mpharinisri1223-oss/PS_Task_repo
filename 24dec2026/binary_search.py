nums = [10, 20, 30, 40, 50, 60, 70]
target = int(input("Enter the number: "))

right = 0
left = len(nums) - 1
position = -1
comparisons = 0

while right <= left:
    mid = (right + left) // 2
    comparisons = comparisons + 1

    if nums[mid] == target:
        position = mid
        break

    elif target < nums[mid]:
        left = mid - 1

    else:
        right = mid + 1

print("Position:", position)
print("Comparisons:", comparisons)
