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
print(type(e))




#typecasting float-->int->complex->bool
height=5.6
print(type(height))
b=int(height)
print(b)
print(type(b))
c=complex(b)
print(c)
print(type(c))
d=bool(c)
print(d)
print(type(d))

#typecasting bool-->int->float->complex
a=10
b=5
c=a>b
print(c)
print(type(c))
d=float(c)
print(d)
print(type(d))
e=complex(d)
print(e)
print(type(e))

#typecasting complex-->int->float->bool
r=22+23j
print(type(r))
s=(int(r.real))
print(s)
print(type(s))
c=float(s)
print(c)
print(type(c))
d=bool(c)
print(d)
print(type(d))

#boolean-->validation and checking cases
password=True
print(type(password))


#convert the above  case -->other types-->int,float,complex
a=int(password)
print(a)
print(type(a))
b=float(password)
c=complex(password)
print(b,c)
d=bool(password)
print(d)



#int,float,bool,complex can perform arithemetic operatios

#print(2+3.5+True+35+2+5j)
print(2+3.5+True-35+2+5j)

print(True * 45)
print(False *0 +35)


#sequence type -->lists,strings,tuple,sets,frozensets,mapping(dict)

#sequence is a collection of objects (same/different)

#lists-->a list is a mutable,ordered ,indexed,heterogenous sequence type
#we will enclose it in square brackets,we sep by commas
subjects=['python',1.5,'mysql',1.5,'aptitude']
print(subjects)
print(type(subjects))
print(len(subjects))#len ()which return the no.of items in a collection
print(subjects[0])#indexing starts at 0 and ends at len(obj)-1
#mutable-->we can modify the elements in the collection
subjects[0]="ram"
print(subjects)

#typecating for above lists-->int,float,complex,bool
a=int(subjects)
print(a)
b=float(subjects)
d=bool(subjects)
print(d)
e=bool([])
print(e)

#strings-->sequence of unicode characters,where we use single,double
#strings are indexed,ordered,immutable sqeuence
name='codegnan'
place='vizag'
place[3]='saketh'#immutable-->we cannot modify
print(name)
print(type(name))
print(len(name))
print(name[2])
print(int(name))
print(bool(name))
print(int('1234'))
c='12.445'
d=float(c)
#print(d)
#print(type(d))
e=[1,2,3]
f=str(e)
print(len(f))#every char is mapping into index"""

#tupless-->it is an indexed,ordered,immutable sequence,we use parenthesis
#to denote the data..
data=(1,2.5,'codegnan')
print(data)
print(type(data))
print(len(data))
print(data[1])
#data[1]='saketh' it raises type error

print(list(data))









































































































