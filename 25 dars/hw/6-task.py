# A va B sonlari berilgan. Bu A < 2 va B >= -2 shartimizga to’g’ri keladimi yoki yoqmi aniqlang.
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a < 2 and b >= -2:
    print("to'g'ri keladi")
else:
    print("to'g'ri kelmaydi")