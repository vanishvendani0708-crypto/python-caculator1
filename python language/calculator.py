# step 1:function for operations of calculator

#function to add two numbers
def add(num1, num2):
    return num1 +num2

#function to substract two numbers
def sub(num1, num2):
    return num1-num2

#function to multiply two numbers 
def mul(num1,num2):
    return num1*num2

#function to divide two numbers 
def divide(num1,num2):
    if num2 == 0:
        return "Cannot divide by zero"
    return num1/num2

#functio to find average of two numbers 
def avg(num1,num2):
    return (num1+num2)/2

#step 2:user input
print ("please slect a operation:\n" \
       "1. addittion\n" \
        "2. substraction\n" \
            "3. multiplication\n" \
                "4. division\n" \
                    "5. average\n")

select = float(input("enter a operation from 1 to 5:"))

num1 = float(input ("enter first number:"))
num2 = float(input ("enter second number:"))

#step 3: print the result 

if select == 1:
    print(num1, "+", num2, "=", \
          add(num1,num2))
    
elif select == 2:
    print(num1, "-", num2, "=", \
          sub(num1,num2))

elif select == 3:
    print(num1, "*", num2, "=", \
          mul(num1,num2))
    
elif select == 4:
    print(num1, "/", num2, "=", \
          divide(num1,num2))

elif select == 5:
    print(num1, "+", num2, "/", "2", "=", \
          avg(num1,num2))
    
else:
    print("invalid operation! please select again!")