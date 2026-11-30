# A, B va C sonlari berilgan. B soni, A va C ni o’rtasidami yoki yoq aniqlang.
import os
os.system("cls")

a, b, c = map(int, input("a, b va c sonlarini kiriting ").split())
if a < b < c or c < b < a:
    print("b o'rtasida")
else:
    print("b o'rtasida emas")