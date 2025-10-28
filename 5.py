# Z viacciferného čísla vytvor dve čísla. 
# Prvé bude obsahovať cifry na párnych miestach (párne miesta počítame odzadu) 
# a druhé bude obsahovať cifry na nepárnych miestach (odzadu) Príklad: a=457812 prve=174 druhe=285
x = int(input("Zadaj cislo "))
prve = 0
druhe = 0
pozicia = 1
while x > 0:
    cifra = x % 10
    if pozicia % 2 == 0:
        prve = prve * 10 + cifra
    else:
        druhe = druhe * 10 + cifra
    x //= 10
    pozicia += 1
print(prve)
print(druhe)