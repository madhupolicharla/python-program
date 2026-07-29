k=[12,36,8,9]
m=list(map(lambda x:x+x,k))
print(m)

n = [12, 15, 7, 18, 20, 21, 25]
k = list(filter(lambda x: (x%3 == 0) ^ (x % 5 == 0), n))
print(k)

a=[1,2,3,4]
from functools import reduce
k=reduce(lambda x,y: x+y,a,10 ) # intial_value must be last after declare the variable
print(k)

n=[[1,2],[3,4],[5,6]]
r=list(map(lambda x:x.append(10),n))
print(r)
print(n)

a=[[1,2],[3,4],[5,6]]
r=list(map(lambda x:x+[5],a))
print(r)

d={"apple":100,"banana":40,"cherry":150}
k=list(filter(lambda x:d[x]>50,d))
print(k)

a=[1,2,3,4,5,6,7,8,9,10]
k=reduce(lambda x,y:x if x>y else y,a)
print(k)

a="qwert"
m=list(filter(lambda x: x not in "aeiouAEIOU" ,a))
print(m)
d=''.join(m)
print(d)

a=['p','y','t','h','o','n']
n=reduce(lambda x,y:x+y,a)
print(n)


