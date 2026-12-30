a = 7
sum = 0

if a > 1:
    for i in range(1, (a // 2) + 1):
        if a % i == 0:
            sum = sum + 1

    if sum == 1:
        print("prime")
    else:
        print("not prime")
else:
    print("not prime")