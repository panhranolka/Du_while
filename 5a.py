# naprogramuj druhú variantu keď čísla majú byť v správnom poradí. t.j prve=471 druhe=582
x = int(input("Zadaj cislo "))
prve = 0
druhe = 0
pozicia = 1
mocnina1 = 1
mocnina2 = 1
while x > 0:
    cislo = x % 10
    if pozicia % 2 == 0:
        prve = prve + cislo * mocnina1
        mocnina1 *= 10
    else:
        druhe = druhe + cislo * mocnina2
        mocnina2 *= 10
    x //= 10
    pozicia += 1
print(prve)
print(druhe)