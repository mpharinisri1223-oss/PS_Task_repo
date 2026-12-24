words = ["banana", "apple", "orange", "grapes"]

smallest = words[0]
i = 1

while i < len(words):
    if words[i] < smallest:
        smallest = words[i]
    i = i + 1

print("First alphabetical string:", smallest)