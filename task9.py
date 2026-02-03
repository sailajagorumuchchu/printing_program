#signal:
'''
light=input()
if light == "red":
    print("stop")
elif light == "orange":
    print("ready")
elif light == "green":
    print("go")
else:
    print("invalid")
'''

#eligible:
'''
python=int(input())
java=int(input())
maths=int(input())
stat=int(input())
age=int(input())
total=python+java+maths+stat
if total>350 and age<18:
    print("eligible")
else:
    print("not eligible")
'''


#marks
marks=float(input())
if marks>50 and marks<=60:
    print("average")
elif marks>=60 and marks<=90:
    print("good")
elif marks>=90 and marks<=100:
    print("excellent")
elif marks<=50:
    print("below average")
else:
    print("fail")
