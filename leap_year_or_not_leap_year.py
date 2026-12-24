years = [2000, 2004, 1900, 2023, 2024, 1600]
# years = int(input("Enter any years:"))

for i in range(0,len(years),+1):
    if years[i] % 400 == 0:
        print(years[i],"It is a leap year")
    elif years[i] % 4 == 0 and years[i] % 100 != 0:
         print(years[i],"It is a leap year")
    else:
        print(years[i],"Not leap a year")
