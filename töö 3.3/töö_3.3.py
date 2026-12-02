#!
print("*** Arvu numbrid ***") 


print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0
    b = arv

    while b > 0:
        number = b % 10
        summa += number
        kogus += 1
        b = b // 10

    print("Arvus on", kogus, "numbrit")
    print("Numbrite summa:", summa)


    
    #2
print("*** Arvu uurimine ***")
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0

    while b > 0:
        number = b % 10
        summa += number

        if number > suurim:
            suurim = number

        b = b // 10

    print("Numbrite summa:", summa)
    print("Suurim number:", suurim)
    print()

    b = arv
    tagurpidi = 0

    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10

    print("Tagurpidi arv:", tagurpidi)

    if tagurpidi == arv:
        print("Arv on palindroom")
    else:
        print("Arv ei ole palindroom")










    
        #3
print("*** Arvude mäng ***")
print()

# =========================================
# Arvu sisestamine
# =========================================

while True:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

# =========================================
# Kontrollime arvu
# =========================================

if a == 0:
    print("Nulliga pole mõtet midagi teha")

else:

    # =====================================
    # 1. Paaris ja paaritud numbrid
    # =====================================

    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()

    b = a
    paaris = 0
    paaritu = 0

    while b > 0:
        number = b % 10

        if number % 2 == 0:
            paaris += 1
        else:
            paaritu += 1

        b = b // 10

    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()

    # =====================================
    # 2. Pöörame sisestatud arvu ümber
    # =====================================

    print("*Pöörame* sisestatud arvu ümber")
    print()

    b = 0
    c = a

    while c > 0:
        number = c % 10
        c = c // 10
        b = b * 10
        b += number

    print("*Pööratud* arv:", b)
    print()

    # =====================================
    # 3. Syracuse'i hüpotees
    # =====================================

    print("Kontrollime Syracuse'i hüpoteesi")
    print()

    c = a

    if c % 2 == 0:
        print("c - Paaris arv. Jagame 2-ga.")
    else:
        print("c - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")

    print()

    while c != 1:
        if c % 2 == 0:
            c = c // 2
        else:
            c = (3 * c + 1) // 2

        print(c, end=" ")

    print()
    print("Jõudsime arvuni 1!")

