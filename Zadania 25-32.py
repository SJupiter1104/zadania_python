import time
print(1)
time.sleep(1)
print(2)
time.sleep(1)
print(3)
time.sleep(1)
print(4)
time.sleep(1)
print(5)

t=1
print(t)
time.sleep(1)
t=t+1
print(t)
time.sleep(1)
t=t+1
print(t)
time.sleep(1)
t=t+1
print(t)
time.sleep(1)
t=t+1
print(t)

czas=int(input("Podaj liczbę sekund"))
if czas < 10:
    time.sleep(czas)
if czas >=10:
    print("Nie będę tyle czekać")

a=time.gmtime()
print(a[3],a[4],a[5])

b=time.gmtime()
time.sleep(60-b[5])
print("Koniec programu")

c1=time.time()
input("5*5=")
c2=time.time()
print("Zajęło Ci to",c2-c1," sekund")

d=time.time()
time.sleep(10)
d1=time.time()
print("Różnica czasu to ",d1-d,"sekund")

print(time.strftime("Aktualna data to:%d %B %Y %H %M %S",time.gmtime()))
