#ola bill:
km=float(input())
if km>1 and km<=5:
    print(km*5)
elif km>=6 and km<=12:
    print((km-5)*6+25)
elif km>=13 and km<=20:
    print((km-12)*8+25+42)
elif km>20 and km<=30:
    print((km-20)*10+25+42+64)
elif km>30:
    print("ride not possible")
else:
    print("not valid km") 
