# Assignment 02 
# Create Calculator 

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number"));
opt = input("Enter Operator: + , - , *, /").strip();

def Calculator(num1 , num2, opt):
 if opt == "+":
  return num1 + num2
  
 elif opt == "-":
  return num1 - num2
   
 elif opt == "*":
  return num1 * num2

 elif opt == "/":
   return num1 / num2
  
 else:
   return ("Invalid Operator");



 
result = Calculator(num1 , num2 , opt);
print("The Result is: ", result);