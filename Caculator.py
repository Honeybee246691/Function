def add(p ,Q):
    return p + Q
def subtract(p , Q):
    return p - Q
def multiply(p , Q):
    return p * Q
def divide(p , Q):
    return p / Q

print("Please select the operation")
print("a . Add")
print("b . Subtract")
print("c . Multiply")
print("d . Divide")

choice = input("Please Enter choice (a/ b/ c/ d/):")

num_1 = int(input("Please Enter the first Number:"))
num_2 = int(input("Please Enter the second Number:"))

if choice == 'a':
    print(num_1, "+" , num_2, "=", add(num_1,num_2))

elif choice == 'b':
    print(num_1, "-" , num_2, "=", subtract(num_1,num_2))   

elif choice == 'c':
    print(num_1, "*" , num_2, "=", multiply(num_1,num_2))    

elif choice == 'd':
    print(num_1, "/" , num_2, "=", divide(num_1,num_2))  

else:
    print("This is an Invalid input")      