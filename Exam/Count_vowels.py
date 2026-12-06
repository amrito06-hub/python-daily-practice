n = input("Enter a string: ")
count = 0

for ch in n:
    if ch.lower() in 'aeiou':
        count += 1
print("Total values count", count)