# Uch xonalik son berilgan. Uning raqamlari bir xil emasligni aniglang.
import os
os.system("cls")

a = abs(int(input("son kiriting ")))
b = a // 100
c = a // 10 % 10
d = a % 10
if b == c and c == d:
    print("raqamlari bir xil")
else:
    print("raqamlari bir xil emas")