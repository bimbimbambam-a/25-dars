# A, B va C sonlari berilgan. A, B va C sonlarini musbatmi shuni aniqlang.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
if a > 0 and b > 0 and c > 0:
    print("hammasi musbat")
else:
    print("hammasi musbat emas")