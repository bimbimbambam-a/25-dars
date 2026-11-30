# Foydalanuvchidan 3 ta son qabul qiling.
# Ularning o'rta arifmetigini chiqaring.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
d = (a + b + c) / 3
print(f"{a}, {b} va {c} ning o'rta arifmetigi {d:g}")  