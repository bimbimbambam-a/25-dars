# A va B sonlari berilgan. Ulardan birinchi katta keyin kichikgini print qiling.
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a > b:
    print(a, b)
else:
    print(b, a)