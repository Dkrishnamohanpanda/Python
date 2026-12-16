age = input("Enter ytour age :")
print (age,type(age))

#print(age + 1) #This will through an error because age is a string and we are trying to add a integer with a strinng
#By default every value we take input by using input function is a string

# Conert Str into int
new_age = int(age) +1

print(new_age)
print("new is",new_age)

print(float(new_age))

#Type Conversion
print(1+2.5) #Implicit #This will convert 1 into 1.0 and then add it with 2.5
#Type Casting 
print(1+int(2.99999)) #Explicit #This will convert 2.99999 into 2 and then add it with 1

