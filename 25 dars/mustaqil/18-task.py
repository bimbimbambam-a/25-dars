# Asos va balandlik beriladi.
# Uchburchak yuzasini toping.
import os
os.system("cls")

a = float(input("asosni kiriting "))
b = float(input("balandlikni kiriting "))
c = a * b / 2
if c == int(c):
    c = int(c)
print(f"uchburchak yuzasi {c}")