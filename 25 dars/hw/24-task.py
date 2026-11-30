# X va Y sonlari berilgan. Ular shaxmat doskasi koordinatalari (X va Y , 1-8 oraliqda). (1, 1) koordinatani qora katak deb olsak, X va Y qaysi rangdagi katakda joylashgan.
import os
os.system("cls")

a, b = map(int, input("a va b sonlarini kiriting ").split())
if a < 1 or a > 8 or b < 1 or b > 8:
    print("son 1 dan 8 gacha bo'lishi kerak")
elif (a + b) % 2 == 0:
    print("qora katak")
else:
    print("oq katak")