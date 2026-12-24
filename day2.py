"""#literals-->these  are the constants assiagned to a variales
name ="condegnan"
age =9
price=45.54
validation=True
print(price)
print(type(price))
print(type(validation))


#punctuators--> they help us in storing data -->[],(),{}
#[]-->lists,()-->tuples,{}-->dictionaries and sets

#operators-->operators perform operations over operands
#+,-,*,/,**,%(modulus),//

price = 1250
discount = 0.10
tax = 0.05
bill =(price-(price*discount))
final_bill =bill+(bill*tax)
print(final_bill)


#datatype -->built-in datatypes-->numeric datatype,boolean datatype
#none type,sequences (collections)-->strings,list,tuples,sets,dictinaries
#(mapping)
#python by default allows types (implicit)

#numeric-->int,float,complex
#integer-->fixed quantities 0-9-->base10

age=22
print(age)
print(type(age))

#float-->discount,prices,temp,pressure,humidity..
discount = 0.5
temperature = 33.5
pressure = 1.56
print(discount)
print(type(temperature))


i4=23
data=2+i4
print(data)
#complex--> real and imaginary
#so i is not needed we use j
data=2+3j
print(data)
print(type(data))

#boolean-->validation tyue/false
valid=True
print(valid)
print(type(valid))

#typecasting-->converting one type to another type
#int-->float,complex,bool
#every built-in datatype is a built-in funcation..

age=9
b=float(age)
print(b)
print(typee(b))
c=float()
print(c)
d=complex(age)#converting to complex type..
print(d)
e=bool(age)  #bool(anything)-->true,bool(noting)-->false
print(e)
print(type(e))"""
