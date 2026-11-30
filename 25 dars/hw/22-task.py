# To’rt xonalik son berilgan. Uning raqamlari chapga ham o’ngga ham bir xil o’qilishini aniqlang.
import os
os.system("cls")

a = abs(int(input("son kiriting ")))
b = a // 1000
c = a // 100 % 10
d = a // 10 % 10
e = a % 10
if b == e and c == d:
    print("chapdan ham, o'ngdan ham bir xil o'qiladi")
else:
    print("chapdan ham, o'ngdan ham bir xil o'qilmaydi")