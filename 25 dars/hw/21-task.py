# Uch xonalik son berilgan. Uning raqamlari o’sish yoki kamayish tartibidami aniqlang.
import os
os.system("cls")

a = abs(int(input("son kiriting ")))
b = a // 100
c = a // 10 % 10
d = a % 10
if b < c < d:
    print("o'sish tartibida")
elif b > c > d:
    print("kamayish tartibida")
else:
    print("o'sish ham, kamayish ham tartibida emas")