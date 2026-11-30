# A soni berilgan. A ni tub son ekanligni aniqlang.(While)
import os
os.system("cls")

a = int(input("son kiriting "))
b = 2
c = 1
if a < 2:
    c = 0
while b * b <= a:
    if a % b == 0:
        c = 0
    b += 1
if c == 1:
    print("tub son")
else:
    print("tub son emas")