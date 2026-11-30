# 3 xonali son berilgan.
# Uni teskari tartibda chiqaring.
import os
os.system("cls")

a = int(input("son kiriting "))
b = a % 10 * 100 + a // 10 % 10 * 10 + a // 100
print(b)