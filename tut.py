
pin_code = 564512
price = 25.56
run_rate = -0.8
val = 5.1e5
com = 5+7j
str1 = "GeekyShows"


print(type(pin_code))
print(type(price))
print(type(run_rate))
print(type(val))
print(type(com))
print(type(str1))
print("==============")

# List
data = [10, 20, -50, 21.3, 'GeekyShows']
data[1] = 40
print(data)
print(type(data))
print("=================")

# tuples
tup1 = (10, 20, -50, 21.3, 'GeekyShows')
print(tup1)
print(type(tup1))

# range
rg = range(5)
print(type(rg))
rg1 = range(10, 20, 2)
print(type(rg1))
print(rg1[1])
print(rg1[-1])

# Set
dta = {10, 20, 30, "Geekyshows", "Alice", "Bob", 40, 30, 20}
print(dta)
print(type(dta))

# dictionery
d1 = {
    101:'rahul',
    102:'raj',
    103:'sonam'
}
d2={
   'rahul':2000,
   'raj':3000,
   'sonam':8000 
}
print(type(d1))
print(d1)
print(type(d2))
print(d2)