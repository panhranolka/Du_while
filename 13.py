# Pre dané číslo vypíšte collatzova postupnost
x = int(input("Zadaj číslo "))
while x != 1:
    print(x)
    if x % 2 == 0:
        x = x // 2
    else:
        x = 3 * x + 1
print(1)