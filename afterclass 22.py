#mapping
def square(n):
    return n*n

number=[1,2,3,4,5]
result=map(square,number)
print(list(result))

#using lambda
n1=[1,2,3,4]
n2=[2,5,6,1]
rslt=map(lambda n1,n2:n1+n2,n1,n2)
print(list(rslt))


#zipping
s1=[1,2,3]
s2=['a','b','c']
s3=list(zip(s1,s2))
print(s3,'/n')

for x,y in zip(s1,s2[::-1]):
    print(x,y)