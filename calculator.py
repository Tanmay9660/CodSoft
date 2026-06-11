#Python program for Calculator

#Function to add two numbers
def add(num1,num2):
    return num1 + num2

#Function to subtract two numbers
def subtract(num1,num2):
    return num1 - num2

#Function to multiply two numbers
def multiply(num1,num2):
    return num1 * num2

#Function to divide two numbers
def divide(num1,num2):
    return num1 / num2

#Function to find average of two numbers
def avg(num1,num2):
    return (num1 + num2)/2


#User Input
print("Please select an operation:\n"\
      "1.Addition\n" \
      "2.Subtraction\n" \
      "3.Multiply\n" \
      "4.Divide\n" \
      "5.Average\n")

select=int(input("Select one option from 1,2,3,4,5:"))

number1=int(input("Enter first number:"))
number2=int(input("Enter second number:"))

#Result
if select==1:
   print(number1 ,"+",number2 ,"= ", \
         add(number1,number2))
   
elif select==2:
   print(number1 ,"-",number2 ,"= ", \
         subtract(number1,number2))   
   
elif select==3:
   print(number1 ,"*",number2 ,"= ", \
         multiply(number1,number2))      
   
elif select==4:
   print(number1 ,"/",number2 ,"= ", \
         divide(number1,number2))      

elif select==5:
   print("(",number1 ,"+",number2, ")" , "/", "2", "= ", \
         avg(number1,number2))            
   
else:
    print("Invalid Operation! Pls select again!")   