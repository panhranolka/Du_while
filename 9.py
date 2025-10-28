# zisti, či je číslo symetrické (použi už naprogramovanú funkciu na počet cifier)
x = int(input("Zadaj cislo "))
povodne = x
pocet = 0
while x > 0:
    x //= 10
    pocet += 1
x = povodne
obratene = 0
while x > 0:
    cifra = x % 10
    obratene = obratene * 10 + cifra
    x //= 10
if povodne == obratene:
    print("Číslo je symetrické")
else:
    print("Číslo nie je symetrické")