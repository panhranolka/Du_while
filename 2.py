# Naprogramuj funkciu, ktorá zistí počet párnych cifier daného čísla.
x = int(input("Zadaj cislo"))
pocet = 0
while x > 0:
    cislo = x % 10
    if cislo % 2==0:
        pocet += 1
    x //= 10
print (pocet)