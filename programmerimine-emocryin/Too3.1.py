# 1️. Sisestatakse 15 arvu.
# Määrata, mitu neist on täisarvud.

for i in range(15):
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
            print(f"{arv} on täisarv. ")
    except ValueError:
            print("Palun sisestage arv.")

# #while kasutades
i = 0
while i < 15:
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
            print(f"{arv} on täisarv. ")
    except ValueError:
            print("Palun sisestage arv.")


# 2.  Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A.
try:
    A = int(input("Sisesta arv A: "))
    summa = 0 
    for i in range(1, A + 1):
        summa += i
    print(f"Summa vahemikus 1 kuni {A} on {summa}.")
except ValueError:
    print("Palun sisestage täisarv.")
# 3. Sisestatakse 8 arvu.
# Leida nende korrutis (ainult positiivsete arvude puhul).
korrutis = 1
for i in range(8):
    try:
        arv = float(input(f"{i + 1}. arv: "))
        if arv > 0:
            korrutis *= arv
    except ValueError:
        print("Palun sisestage arv.")
print(f"Positivsete arvude korrutis on {korrutis}.")


# 4.  Koosta programm, mis väljastab ekraanile arvude ruudud vahemikus 10 kuni 20.

for i in range(10,21):
    print(f"{i}^2 = {i**2}") 
i = 10
while i <= 20:
    print(f"{i}^2 = {i**2}")
    i+= 1

#5.  Koosta programm, mis arvutab ainult negatiivsete arvude summa N sisestatud arvu seast.
# N väärtus sisestatakse klaviatuurilt.
N = int(input("N: "))
summa = 0
i = 0

while i < N:
    arv = int(input("Sisesta arv: "))
    if arv < 0:
        summa += arv
    i += 1

print("Summa:", summa)

#6. Klaviatuurilt sisestatakse N arvu.
# Koosta programm, mis määrab sisestatud arvude seast:

# negatiivsete arvude arvu,

# positiivsete arvude arvu,

# nullide arvu.
# (N väärtus sisestatakse klaviatuurilt.)

try:
    N = int(input("Sisesta arvude kogus N: "))
    negatiivsed = 0
    posutiivsed = 0 
    nullid = 0
    for i in range(N):
        try:   
            arv = float(input(f"{i+1}. arv: "))
            if arv < 0:
                negatiivsed +=1
            elif arv > 0:
                positiivsed += 1
            else: 
                nullid += 1
        except ValueError:
                print ("Palun sisestage arv.")
    print(f"Negatiivsete arvude arv: {negatiivsed}")
    print(f"Positiivsete arvude arv: {positiivsed}")
    print(f"Nullide arv: {nullid}")
except ValueError:
    print("Palun sisestage täisarv.") 

#7. Väljastada ekraanile arvud, mis on K-ga jaguvad vahemikust [A, B].

A = int(input("Sisesta vahemiku algus (A): "))
B = int(input("Sisesta vahemiku lõpp (B): "))
K = int(input("Sisesta jagaja (K): "))

for i in range(A, B + 1):
    if i % K == 0:
        print(i)


#Iseseisev töö 5 ülesanned 
while True:
    print("\nTee valik: ")

    print("1. naturaalarvud 100-st kuni 1000-ni.(13.)")
    print("2. Kirjuta programm, mis väljastab 10 rida, igal real arvud 0-st kuni 9-ni.(15.)")
    print("3. Kirjutage programm, mis väljastab veeruna kasutaja määratud arvu korrutustabeli järgmises vormis(17.)")
    print("4. Kaks kahekohalist arvu, mis on kirjutatud üksteise järel, moodustavad neljakohalise arvu, mis jagub nende korrutisega. Leia need arvud.(26.)")
    print("5. Spongi Bob praeb kotlette 🍔(31.)")
    
    valik=input("Vali tegevus: ")
    if valik == "0":
        break


# 1️. Sisestatakse 15 arvu.
# Määrata, mitu neist on täisarvud.

for i in range(15):
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
            print(f"{arv} on täisarv. ")
    except ValueError:
            print("Palun sisestage arv.")

# #while kasutades
i = 0
while i < 15:
    try:
        arv=float(input(f"{i+1}. arv: "))
        if arv.is_integer():
            print(f"{arv} on täisarv. ")
    except ValueError:
            print("Palun sisestage arv.")

# 2. Kirjuta programm, mis väljastab 10 rida, igal real arvud 0-st kuni 9-ni.


    