# A soni berilgan. Uni juft va 2 xonalik son ekanligni aniqlang.
import os
os.system("cls")

a = int(input("son kiriting "))
if a % 2 == 0 and 10 <= abs(a) <= 99:
    print("juft va 2 xonali son")
else:
    print("juft va 2 xonali son emas")