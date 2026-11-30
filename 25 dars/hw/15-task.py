# A va B sonlari berilgan. A yoki B ni toq son ekanligini aniqlang
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a % 2 != 0 or b % 2 != 0:
    print("kamida bittasi toq")
else:
    print("ikkalasi ham juft")