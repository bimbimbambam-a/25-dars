# A va B sonlari berilgan. A va B ni , yani ikkalasi ham toq sonlar ekanligini aniqlang
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a % 2 != 0 and b % 2 != 0:
    print("ikkalasi ham toq")
else:
    print("ikkalasi ham toq emas")