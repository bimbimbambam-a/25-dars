# 3 xonali son berilgan.
# Uning yuzlar, o‘nlar va birlar xonasidagi raqamlarni chiqaring.

import os
os.system("cls")
a = int(input("son kiriting "))

print("yuzlar xonasi", a // 100  )
print("onlar xonasi", a // 10 % 10 )
print("birlik xonasi ", a % 10 )