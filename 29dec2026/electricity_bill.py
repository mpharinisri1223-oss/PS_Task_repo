units = [350, 150, 100]
total = 0

for i in range(0,len(units),+1):
    if units[i] <= 100:
        bill = units[i] * 8
        total = total + bill
    elif units[i] <= 300:
        bill = (100 * 8) + (units[i] - 100) * 12
        total = total + bill
    else:
        bill = (100 * 8) + (200 * 12) + (units[i] - 300) * 15
        total = total + bill
print(total)