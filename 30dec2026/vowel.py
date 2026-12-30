word = input("Enter a word: ")
count = 0

for i in range(0,len(word),+1):
    words = word.lower()
    if words[i] in "aeiou":
        count = count + 1

print(count)