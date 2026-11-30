# A, B va C sonlari berilgan. A < B < C shartimizga to’g’ri keladimi yoki yoqmi aniqlang.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
if a < b < c:
    print("to'g'ri keladi")
else:
    print("to'g'ri kelmaydi")