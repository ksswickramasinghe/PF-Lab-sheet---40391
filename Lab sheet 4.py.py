
#01
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

print("\n---  Before Swapping ---")
print("Num1:", num1)
print("Num2:", num2)

x = num1  
num1 = num2  
num2 = x  

print("\n---  After Swapping ---")
print("Num1:", num1)
print("Num2:", num2)

#02
attendance = float(input("Enter student’s attendance:"))

if attendance >= 75:
    print("--- The student is eligible ---")

else:
    print("--- The student is not eligible ---")

#03
salarly = int(input("Enter employee’s salary:"))
bonus = 0

if salarly >= 100000:
    bonus = salarly*0.15
    print("The bonus based on the salary range is:",bonus)

elif salarly > 50000:
    bonus = salarly*0.10
    print("The bonus based on the salary range is:",bonus)

else:
    bonus = salarly*0.5
    print("The bonus based on the salary range is:",bonus)

#04

income = int(input("Enter  person’s income:"))
tax = 0

if salarly >= 100000:
    tax = income*0.2
    print("Tax is:",tax)

elif salarly > 50000:
    tax = income*0.1
    print("Tax is:",tax)

else:
    tax = 0
    print("Tax is:",tax)

#05
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))


if num1 == num2 == num3:
    print("All three numbers are equal.")
else:
    
    largest = max(num1, num2, num3)
    print(f"The largest number is: ",largest)

#05
num1 = float(input("Enter the number 1: "))
num2 = float(input("Enter the number 2: "))
num3 = float(input("Enter the number 3: "))

if num1 == num2 == num3:
    print("All three numbers are equal.")


elif num1 == num2 and num1 > num3:
    print("Number 1 and Number 2 are equal and they are the largest numbers.")


elif num2 == num3 and num2 > num1:
    print("Number 2 and Number 3 are equal and they are the largest numbers.")


elif num1 == num3 and num1 > num2:
    print("Number 1 and Number 3 are equal and they are the largest numbers.")


elif num1 > num2 and num1 > num3:
    print("Number 1 is the largest number.")

elif num2 > num1 and num2 > num3:
    print("Number 2 is the largest number.")

else:
    print("Number 3 is the largest number.")

#06
GPA=float(input("Enter student’s GPA"))
income=int(input("Enter family income"))
if GPA>=3.5 and income < 30000:
    print("Full scholarship")
elif GPA >= 3.0 and income < 50000:
    print("Partial scholarship")
else:
    print("No scholarship")

#7
extra_charge = 0
weight = float(input("Enter the baggage weight:"))
if weight <= 20:
    print("There is no charge")
    print("Thank you")
elif weight <=30 :
    extra_charge = (weight-20)*200
    print("You have extra baggage weight")
    print("Extra charge is",extra_charge)
else:
    print("The baggage weight is exceed 30kg")
    print("The baggage is not allowed")

#8
correct_pin = "1234"
user_pin = int(input("enter your pin"))

if user_pin == 1234 :
    print("Your pin is correct")
    acc_balance = float(input("enter your acc balance"))
    withd_amount = float(input("enter your withdrawal amount"))
    remaining_balance = acc_balance -withd_amount
    if withd_amount<acc_balance :
        
        if remaining_balance>=500:
            print("Remaining balance is RS:",remaining_balance)
        else:
            print("The remaining balance after withdrawal is at least 500")
            
    else:
        print("The withdrawal amount does not exceed the account balannce")
        print("Try again later")

else :
    print("incorrect pin")
    print("Enter the correct pin and try again later")




