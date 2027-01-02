#sets,frozensets and mapping (dictionaries)
#sets-->a set is a unique collection of similar or disimilar  elements
#we use set()to create a set..when we start inserting the elements-->{}
#by separating commas .a set  is an unordered collection,mutable,unindexed

data=set()
print(data)
print(len(data))
print(type(data))
data=set([1,2,3,4,5,2,3,4])
print(data)
print(len(data))
subjects={'python','aptitude','sql'}
print(subjects)
print(type(subjects))

#typecasting -->set-->int,float,bool,str,list,tuple..
#b=int(data)
#print(b)
c=bool(data)
d=complex(float(int(bool(set()))))
print(d)
print(type(d))

f=list({1,2,3,4,2,3})
print(f)
print(len(f))
print(type(f))

g=tuple({1,2,3,4,2,3})
print(g)
print(len(g))

h=str({1,3,4,5,})
print(h)
print(len(h))


#frozensets->frozensets are immutable,unindexed,unordered,unique values
g=frozenset((1,2,3,4,5,5,6))
print(g)
print(type(g))
print(len(g))

#typecasting of a frozenset-->bool,str,set,list,tuple...
b=set(g)
print(b)
print(type(b))
s=bool(b)
print(s)
print(type(s))

#mapping objects(dictionaries)-->ordered,mutable collection,we have
#key-value pairs,keys must be unique and indexed by keys
#values can be duplicates

user={'id':'cgvi0300',
      'name':'rmau',
      'batch':'da-vs-010',
      'place':'vizg'}

print(user)
print(len(user))
print(user['name'],user['id'])
print(user["name"])
#typecasting for dictionary-->bool,set,list,tuple,str,frozenset..."""

#comments-->single line comments-->
#multi line comments (doc string)-->triple single quotes

#operators-->operation perform operations over operands
#arithemtic operators -->+,-,*,/(float division),//(flooring division)
#%(modulus),**(exponential)
#logical operators --->and,or,not
#identity operators -->is,is not
#membership operators -->in,not in
#bitwise operators


price=44
quantity=2
print(price * quantity)
print(price / 2)#result is always float
print(price //2)#return result in integer
print(price%2)#returns remainder
print(price **2)















