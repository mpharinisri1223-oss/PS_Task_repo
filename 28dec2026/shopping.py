n = int(input("Enter the list:"))
prices = {
    "M": 500,"J": 3000,"T": 1500,"P": 10
}

names = {
    "M": "Mugs","J": "Jeans","T": "Tshirt","P": "Pens"
}

total = 0
for i in range(0,n,+1):
    item, quantity = input().split()
    quantity = int(quantity)
    price = prices[item] * quantity
    total = total + price
print(total)