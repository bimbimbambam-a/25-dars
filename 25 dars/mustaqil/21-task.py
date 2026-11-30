# a, b, c tomonlari berilgan.
# Yuzasini toping.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
print(2 * (a * b + b * c + a * c))