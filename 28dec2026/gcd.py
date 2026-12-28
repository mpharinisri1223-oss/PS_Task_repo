a = int(input("Enter the 1st number:"))
b = int(input("Enter the 2nd number:"))
c = int(input("Enter the 3rd number:"))

min_num = min(a, b, c)

for i in range(1,min_num+1,+1):
    if a % i == 0 and b % i == 0 and c % i == 0:
        gcd = i
print(gcd)