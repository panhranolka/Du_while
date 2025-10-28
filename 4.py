# Naprogramuj funkciu, ktorá dané číslo vypíše odzadu.
x = int(input("Zadaj cislo "))
obratene = 0
while x > 0:
    cislo = x % 10
    obratene = obratene *10 + cislo
    x //= 10
print (obratene)