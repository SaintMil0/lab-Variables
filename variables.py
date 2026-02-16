
num1 = 100
print(type(num1))  

# Float variable
num2 = 10.5
print(type(num2)) 


num3 = float(1000)
print(num3)  


str1 = "Hello World"
print(str1)  

str2 = 'Single quote can also be used'
print(str2)  





var1 = 10

print(hex(id(var1)))

var2 = 100

print(hex(id(var2)))

str1 = "Hello"
str2 = "World"


print(hex(id(str1[0])), hex(id(str1[1])))  # H, e


print("str1 characters:")
print(f"H: {hex(id(str1[0]))}")
print(f"e: {hex(id(str1[1]))}")
print(f"l: {hex(id(str1[2]))}")
print(f"l: {hex(id(str1[3]))}")
print(f"o: {hex(id(str1[4]))}")

print("\nstr2 characters:")
print(f"W: {hex(id(str2[0]))}")
print(f"o: {hex(id(str2[1]))}")
print(f"r: {hex(id(str2[2]))}")
print(f"l: {hex(id(str2[3]))}")
print(f"d: {hex(id(str2[4]))}")

x = "dog"
y = "cat"

animals = x + y
print(animals)

print("the " + x + " chases the " + y)

print(x * 4)



x = 50
x = x + 1
print(x)  


x = 50
x += 1
print(x)  
