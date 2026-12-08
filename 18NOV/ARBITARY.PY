# arbitary arguement funciton arbitary arguement variable arguemnt 
def add(*x):
    print(x)
    print(type(x))
    print(sum(x))

add(10)
add(20,30)
add(40,50,30)

'''
(10,)
<class 'tuple'>
10
(20, 30)
<class 'tuple'>
50
(40, 50, 30)
<class 'tuple'>
120
'''

# seven key value me value lena  keyword
def product(name,code,price):
    print(name,code,price)


product(name="jayesh",code=121,price=1234)


# arbitary keyword value funciton **se dictonary bn jayega 
def product(**dict):
    print(dict)

product(name="jayesh",classes=121,fees=1234)