num=int(input("enter a number"))
t=num
numlen=0

while t>0:
    numlen=numlen+1
    t=t//10

if numlen>=4:
    numlen=numlen//2
    chk=0
    while num>0:
        rem=num%10
        if chk==numlen:
            midone=rem
        elif chk==numlen-1:
            midtwo=rem
            num=num//10
            chk=chk+1
    product=midone*midtwo
    print("product is",product)
else:
    print("its not a 4 or more digit number")
