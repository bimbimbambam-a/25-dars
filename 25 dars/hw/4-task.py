# A soni berilgan. A musbat bolsa unga 2 qoshilsin, agar u manfiy bo’lsa unda 2 ayrilsin.
import os
os.system("cls")

a = int(input("son kiriting "))
if a > 0:
    a = a + 2
elif a < 0:
    a = a - 2
print("natija", a)