# A, B va C sonlari berilgan.
# A → B, B → C, C → A ko'rinishida almashtiring.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
a, b, c = c, a, b
print("A =", a)
print("B =", b)
print("C =", c)