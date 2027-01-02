#price as 300 dicount is 10%,gst 5% what is final price..
price=float(input())
discount=float(input("enter the discount :"))
gst=float(input("enter the gst :"))
discount_amount=price-(price*discount)
print(discount_amount)
final_price=discount_amount+(discount_amount*gst)
print(discount_amount)
print(final_price)

#multiple integer inputs
age,score,marks=map(int,input().split())#space separated values
print(age)
print(score)
print(marks)
#float inputs                    
age,score,marks=map(int,input().split(','))#comman separated values
print(age)
print(score)
print(marks)
#group of strings
name,sudject=map(str,input("enter the details :").split(','))
print(name,subject)

#list of integers
ages=list(map(int,input().split(',')))
print(ages)"

#identity operators-->these operators will help us to verify
#the identity of an object-->refer memory location
#is , is not-->id()
a=25
b=25
print(id(a))
print(id(b))
print(a is b)
print(id(12.5))
print(12.5 is 12.5)

a=[1,3,4]
b=a
print(b)
print(id(a))
print(id(b))
print(a is b)

c=[1,3,4]
print(a==c)
print(id(a))
print(id(c))
print(a is c)#as we referring with new object id is different
print(a is not c)


#bitwise operators:perform bitwise-->&,|,^
AND
OR
NOT







      
                    
