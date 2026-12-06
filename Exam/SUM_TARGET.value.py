numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target value: "))

seen = set()
found = False

print("Pairs are:")

for num in numbers:
    need = target - num
    if need in seen:
        print(need, num)
        found = True
    seen.add(num)

if not found:
    print("No pair found")
    