num = int(input("Enter a number: "))
n = int(input("Enter a skipping number: "))

for i in range(1, num+1):
    if i % n == 0:
       continue
    print(i)