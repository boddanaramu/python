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
#convert to int float,bool,str,list







