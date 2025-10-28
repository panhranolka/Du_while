# Naprogramuj funkciu, ktorá vráti strednú cifru ( v prípade nepárneho počtu cifier) 
# resp. priemer dvoch “stredných” cifier v prípade párneho počtu cifier pôvodného čísla 
# (využite už predtým naprogramovanú funkciu na počet cifier daného čísla)
x = int(input("Zadaj cislo "))
pocet = 0
while x > 0:
    x //= 10
    pocet += 1
pozicia = 0
prva = 0
druha = 0
while x > 0:
    pozicia += 1
    cifra = x % 10
    if pocet % 2 == 1 and pozicia == pocet // 2 + 1:
        stredna = cifra
    if pocet % 2 == 0 and (pozicia == pocet // 2 or pozicia == pocet // 2 + 1):
        if prva == 0:
            prva = cifra
        else:
            druha = cifra
    x //= 10
if pocet % 2 == 1:
    print(stredna)
else:
    priemer = (prva + druha) / 2
    print(priemer)