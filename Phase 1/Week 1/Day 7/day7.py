# Typecasting in Python

#Example of String
a = "3" #String
b = "9" #String
print(a + b) #Expected Output 39
print(int(a) + int(b)) #Expected Output 12
print(str(a) + str(b)) #Expected Output 39

#Example of Integer
a = 2 #Integer
b = 5 #Integer
print(a + b) #Expected Output 7
print(str(a) + str(b)) #Expected Output 25
print(int(a) + int(b)) #Expected Output 7

#Example of Float
a = 2.2 #Float
b = 4 #Integer
print(a + b) #Expected Output 6.2
print(str(a) + str(b)) #Expected Output 2.24
print(int(a) + int(b)) #Expected Output 6

#Example of Boolean
a = 5
b = 6
print(a) #Expected Output 5
print(b) #Expected Output 6
print(0) #Expected Output 0
print(a == b) #Expected Output False
print(a < b) #Expected Output True
print(a > b) #Expected Output False