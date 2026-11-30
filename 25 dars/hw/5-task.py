# A va B sonlari berilgan. Bu A > 3 va B <= 6 shartimizga to’g’ri keladimi yoki yoqmi aniqlang.
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a > 3 and b <= 6:
    print("to'g'ri keladi")
else:
    print("to'g'ri kelmaydi")