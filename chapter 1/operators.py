print ("There are many types of operators in python")

# arithmatic operator
a = 3
b = 3

sum = a+b

print ("3+3:", sum)  #add
print ("3-3:", a-b)  #subtract
print ("3*3:", a*b)  #multiplay
print ("3/3:", a/b)  #divide
print ("3%3:", a%b)  #riminder

power1 = 2
power1 **= 5
print ("2**=5", power1)  #2 the power 5 


# ``````````````````````````````````````````````````````````
# logical operators
print(not False)
print(not True)

# example 
x = 3
y = 5
print(not (x<y))               


# ``````````````````````````````````````````````````````````````
'''AND operator :  
in AND operator must have two value and 
second both are must be true than and only than it will result True otherwise False'''

val1 = True
val2 = False
print("AND operator:", val1 and val2)


# ``````````````````````````````````````````````````````````````
'''OR operator : 
in OR operator at least one value is must be true 
than and only than it will be result True otherwise False'''

print("OR operator:", val1 or val2)

p = 4
q = 6
print("OR:", p==q or p<q)


# ``````````````````````````````````````````````````````````````
x , y, z = "apple" , "mango", "cherry"
print(x, y, z)
print(x+z)


fruits = ["red", "yellow", "pink"]
x, y, z = fruits
print(x)
print(y)
print(z)


x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0
print(x,y,z)
