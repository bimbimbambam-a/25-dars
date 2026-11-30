# -999 dan 999 oraligida son berilgan. Uni musbat yoki manfiyligni va nechi xonaligini aniqlang.
import os
os.system("cls")

a = int(input("son kiriting "))
if a < -999 or a > 999:
    print("son oraliqdan tashqarida")
else:
    b = abs(a)
    if a > 0:
        print("musbat", end=", ")
    elif a < 0:
        print("manfiy", end=", ")
    else:
        print("nol", end=", ")
    if b < 10:
        print("1 xonali")
    elif b < 100:
        print("2 xonali")
    else:
        print("3 xonali")