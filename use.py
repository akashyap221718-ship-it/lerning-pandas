numerator=8
denominator=666
list1=[]
x=numerator//denominator
a=numerator%denominator
print(x)
y=str(x)+"."

print(y)
while a!=0 and a not in list1:
    a = a * 10

    if a in list1:



        break
    #a = a * 10

    #x = x * 10
    if a//denominator>0:
        list1.append(a)
        y+=str(a//denominator)
        a=a%denominator


    else:
        a=a*10
        y+="0"
        #list1.append(0)

        print(y,list1)

print(y,list1,type(y))










