# A, B va C sonlari berilgan. Ulardan ikki eng katta sonlarni yig’indisini aniqlang.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
d = a
if b < d:
    d = b
if c < d:
    d = c
print("yig'indi", a + b + c - d)