
for i in range(100,-1,-20):
    print(i)
   
#01)
#initialization
count= 1
#variables
total=0
avg=0
while count<=5 :
    
    marks= float(input(f"enter your marks {count}:"))
    total=total+marks
    count=count+1
    avg =total/5

if avg>=50:
    print("Pass")
else:
    print("Fial")

print("Your average mark is :",avg)
print("Your total mark is :",total)

#02
while True:
    pin=input("Enter your correct pin:")
    if pin=="1234":
        print("Access granted")
        break
    else:
        print("Pin is incorrect. Please try again later.")

#03
total=0
disc=0
for i in range(1,6):
    price = float(input(f"Enter the price of item {i} : "))
    total += price
if total >5000:
    disc=total*0.2
    final=total - disc
    print("total amount :Rs",total)
    print("Discount applied :Rs",disc)
    print("final payable amount :Rs",final)
    
else:
    print("total amount :Rs",total)

#04
odd = 0
even = 0

for i in range(1,6):
    num = int(input(f"Enter a number {i}:"))
    if num%2 == 0:
        print(f"Number {i} is an even number")
        even += 1
    else :
        print(f"Number {i} is an odd number")
        odd += 1
print("\n-------------------------------------")        
print("Total count of even numbers :",even)
print("Total count of odd numbers :",odd)
print("-------------------------------------")        

#05
total_depo = 0.0

while True:
    
    depo = float(input("Enter deposit amount (enter o to stop):"))
    if depo == 0:
        break
    else:
        total_depo += depo

print(f"\nTotal diposited amount: RS.{total_depo:.2f}")        

if total_depo >= 10000:
    print("Premium Customer (your total deposit >= 10000 )")
else :
    print("Regular Customer (your total deposit < 10000 )")

#06
correct_password = "admin"
attempts = 0

while attempts < 3:
    pin = input("Enter password:")

    if pin == correct_password:
        print("Login Successful")
        break
    else:
        attempts += 1
        print(f"Incorrect pin. Attempts remaining: {3 - attempts}")

if attempts == 3:
    print("Account Locked")

#07
total_units = 0

for i in range(3):
    units = float(input(f"Enter electricity units for month {i+1}: "))
    total_units += units

print(f"\nTotal units consumed: {total_units}")

if total_units > 300:
    print("Usage Status: High Usage")
else:
    print("Usage Status: Normal Usage")


#08
count = 0

for i in range(5):
    stock_que = int(input(f"Enter the stock quantity {i+1} :"))
    if stock_que < 10:
        count += 1
print("\nThe number of products that are considered low in stock :",count)

#09
high_tem = 0
print("Enter temperature values (Enter -1 to stop)")
while True:
    temp = int(input("Enter temperature values:"))
    if temp == -1 :
        break
    if temp > 30:
        high_tem += 1

print("\nThe count of high-temperature readings :",high_tem)

#10
commission = 0
for i in range(4):
    sales_amount = float(input(f"Enter the sales amount for {i+1} employee:"))
    if sales_amount >= 5000:
        commission = sales_amount*0.1
        print(f"commission of the sales amount : Rs.{commission:.2f}\n")
    else:
        print("No commission is awarded. \n")
        
        

            
        
    
    

