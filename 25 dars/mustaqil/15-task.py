# 3 ta son qabul qilinadi.
# Yig'indi va o'rtacha qiymat chiqarilsin.
import os
os.system("cls")

a = int(input("birinchi sonni kiriting "))
b = int(input("ikkinchi sonni kiriting "))
c = int(input("uchinchi sonni kiriting "))
d = a + b + c
print(f"o'rtacha {d / 3:g}")
print("yig'indisi", d)