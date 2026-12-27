n = int(input("Enter a number: "))

digits = len(str(n))

temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp = temp // 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
