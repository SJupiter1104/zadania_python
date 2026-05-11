import time
odp=int(input("sekundy: "))
t=time.gmtime()
if odp==t[5]:
    print("Gratulacje!")
else:
    print("Spróbuj jeszcze raz!")

p=0
if int(input("Ile to 5*5?"))==25:
    print("Bardzo dobrze!")
    p=p+1
else:
    print("Zła odpowiedź!")
if input("Kiedy Jupik ma urodziny? (dzień liczbowo i miesiąc słownie)")==("11 kwietnia"):
    print("Super!")
    p=p+1
else:
    print("Niestety!")
if input("Jakiej rasy jest?")==("rosyjski niebieski"):
    print("Dobra odpowiedź!")
    p=p+1
else:
    print("Odpowiedziałeś źle!")
print("Twoje punkty wynoszą",p)

import random
a=3
b=3*a
print(random.randint(a,b))

c=input("Podaj tekst:")
print(c*(random.randint(1,15)))

d=(random.randint(1,100))
e=(random.randint(1,100))
f=int(d-e)
if d-e==f:
    print("Dobrze!")
