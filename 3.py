# Naprogramuj funkciu, ktorá vráti počet cifier daného celého čísla.
x = int(input("Zadaj cislo "))
pocet = 0
while x > 0:
    x //= 10
    pocet += 1
print (pocet)