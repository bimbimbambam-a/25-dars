# A va B sonlari berilgan (float tipida). Ularning qaysi birida qo’ldiq qismi kichik bo’lsa shu sonni aniqlang.
import os
os.system("cls")

a, b = map(float, input("a va b sonlarini kiriting ").split())
c = abs(a) % 1
d = abs(b) % 1
if c < d:
    print("kasr qismi kichik son", a)
elif d < c:
    print("kasr qismi kichik son", b)
else:
    print("kasr qismlari teng")