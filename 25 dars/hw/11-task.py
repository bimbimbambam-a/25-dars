# A, B va C sonlari berilgan. Ulardan nechtasi musbat ekanligni aniqlang.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
d = 0
if a > 0:
    d += 1
if b > 0:
    d += 1
if c > 0:
    d += 1
print("musbat sonlar soni", d)