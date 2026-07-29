# def greet(name: str,age:int)->None:
#     """just experimental with function"""
#     print(f'Hello, {name}')
#     print(f'age, {age} ')
# print(greet.__name__)
# print(greet.__doc__)
# print(greet.__class__.__name__)
# print(greet.__class__.__doc__)
# print(greet.__closure__)
# greet('Michael',21)
# print(greet.__class__)

# def fun(x:int, y:int)->int:
#     return x+y
# print(fun("hello","hi"))

k=[12,36,8,9]
m=list(map(lambda x:x*x,k))
print(m)


n = [12, 15, 7, 18, 20, 21, 25]
k = list(filter(lambda x: (x%4 == 0) ^ (x % 5 == 0), n))
print(k) 