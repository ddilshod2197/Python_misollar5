# 1-ANAGRAMMA TEKSHIRUVCHI
def anagramma(soz1, soz2):
    return sorted(soz1.lower()) == sorted(soz2.lower())

s1 = input("1-so'zni kiriting: ")
s2 = input("2-so'zni kiriting: ")

if anagramma(s1, s2):
    print("Bu so'zlar anagramma ✅")
else:
    print("Bu so'zlar anagramma emas ❌")

# 2-KVADRAT TENGLAMA YECHUVCHI
import math

a = float(input("a ni kiriting: "))
b = float(input("b ni kiriting: "))
c = float(input("c ni kiriting: "))

D = b**2 - 4*a*c
print("Diskriminant:", D)

if D > 0:
    x1 = (-b + math.sqrt(D)) / (2*a)
    x2 = (-b - math.sqrt(D)) / (2*a)
    print("Ildizlar:", x1, x2)
elif D == 0:
    x = -b / (2*a)
    print("Bitta ildiz:", x)
else:
    print("Haqiqiy ildiz yo‘q")

# 3-MATRITSALARNI QO‘SHISH (3×3)
A = []
B = []

print("1-matritsani kiriting:")
for i in range(3):
    A.append(list(map(int, input().split())))

print("2-matritsani kiriting:")
for i in range(3):
    B.append(list(map(int, input().split())))

C = [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]

print("Natija:")
for row in C:
    print(row)

# 4-CAESAR SHIFRI (shifrlash va deshifrlash)
def caesar_shifr(matn, siljish):
    natija = ""
    for harf in matn:
        if harf.isalpha():
            boshlanish = ord('a') if harf.islower() else ord('A')
            natija += chr((ord(harf) - boshlanish + siljish) % 26 + boshlanish)
        else:
            natija += harf
    return natija

matn = input("Matnni kiriting: ")
k = int(input("Siljish soni: "))

shifr = caesar_shifr(matn, k)
deshifr = caesar_shifr(shifr, -k)

print("Shifrlangan:", shifr)
print("Deshifrlangan:", deshifr)

# 5-O‘YIN: RAQAMNI TOPISH 🎮
import random

sirli_raqam = random.randint(1, 100)
urinish = 0

print("Men 1 dan 100 gacha raqam o'yladim!")

while True:
    taxmin = int(input("Taxminingizni kiriting: "))
    urinish += 1

    if taxmin < sirli_raqam:
        print("Katta ⬆️")
    elif taxmin > sirli_raqam:
        print("Kichik ⬇️")
    else:
        print(f"Topdingiz! 🎉 Urinishlar soni: {urinish}")
        break
