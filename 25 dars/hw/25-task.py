# X1 va Y1, X2 va Y2 sonlari berilgan. Ular 1-8 oraliqda. X1,Y1 va X2,Y2 lar bir xil rangdagi katakdami shuni aniqlang.
import os
os.system("cls")

a, b = map(int, input("birinchi katak uchun a va b sonlarini kiriting ").split())
c, d = map(int, input("ikkinchi katak uchun c va d sonlarini kiriting ").split())
if (a + b) % 2 == (c + d) % 2:
    print("bir xil rangdagi katak")
else:
    print("har xil rangdagi katak")