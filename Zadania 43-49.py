a=int(input("Podaj swoją ocenę"))
if a>=2 and a<=6:
    print("Zdałeś")

b=input("Podaj tekst")
if b.find("!")>=0 or b.find("@")>=0 or b.find("#")>=0 or b.find("$")>=0:
    print("Znalazłem znak specjalny")

import random
c=random.randint(1,4)
d=random.randint(1,10)
e=random.randint(1,10)
if c==1:
    print(d,"+",e,"=",int(d+e))
elif c==2:
    print(d,"-",e,"=",int(d-e))
elif c==3:
    print(d,"*",e,"=",int(d*e))
else:
    print(d,"/",e,"=",float(d/e))

print("Powiem Ci, ile dany miesiąc ma dni")
f=input("Miesiąc:")
if f==("Styczeń") or f==("Marzec") or f==("Maj") or f==("Lipiec") or f==("Sierpień") or f==("Październik") or f==("Grudzień"):
    print(31)
elif f==("Kwiecień") or f==("Czerwiec") or f==("Wrzesień") or f==("Listopad"):
    print(30)
elif f==("Luty"):
    print("28 lub 29")
else:
    print("Źle wpisałeś")
