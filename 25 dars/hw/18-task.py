# A soni berilgan. Uni toq va 3 xonlik son ekanligini aniqlang.
import os
os.system("cls")

a = int(input("son kiriting "))
if a % 2 != 0 and 100 <= abs(a) <= 999:
    print("toq va 3 xonali son")
else:
    print("toq va 3 xonali son emas")