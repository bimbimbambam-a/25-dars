# Ovqat narxi va xizmat foizi beriladi.
# Xizmat haqqi va umumiy summani chiqaring.
import os
os.system("cls")

a = float(input("ovqat narxini kiriting "))
b = float(input("xizmat foizini kiriting "))
c = a * b / 100
print(f"xizmat haqqi {c:g} so'm")
print(f"hammasi {a + c:g} so'm bo'ladi")