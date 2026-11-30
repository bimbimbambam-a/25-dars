# X va Y sonlari berilgan. Bu sonlar koordinata o’qining qaysi chorakgida ekanligni aniqlang.
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a > 0 and b > 0:
    print("1-chorak")
elif a < 0 and b > 0:
    print("2-chorak")
elif a < 0 and b < 0:
    print("3-chorak")
elif a > 0 and b < 0:
    print("4-chorak")
else:
    print("nuqta o'qda yotadi")