i = 1
total = 0

while i <= 10:
    total += i
    i += 1

print(total)
i = 1

while i <= 10:
    print("2 x", i, "=", 2*i)
    i += 1
    i = 10

while i >= 1:
    print(i)
    i -= 1
    num = 12345
count = 0

while num > 0:
    count += 1
    num //= 10

print(count)
num = 5
fact = 1

while num > 0:
    fact *= num
    num -= 1

print(fact)