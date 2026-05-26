#01
i=1
low=0
total=0
avg=0
while i<=6:
    mark=float(input("Enter your mark"))
    i=i+1
    total=total+mark
    avg=total/6
    if mark<50:
        low=low+1
        if avg>=60:
            print("Excellent Performance")
        elif avg>=50:
            print("Pass")
        else:
            print("Fail")
   else:
       Print("")

#01 using for loop
total=0
avg=0
c_f_sub=0
for i in range(1,7):
    mark=float(input(f"Enter your mark {i}:"))
    #total=total+mark
    total+=mark
    #print(total)
    if mark<50:
        c_f_sub+=1
avg=total/6
print("Total marks:",total)
print("Average marks:",avg)
print("c_f_sub:",c_f_sub)

if avg>=60 and c_f_sub ==0:
    print("Excellent Performance")
elif avg>=50:
    print("Pass")
else:
    print("Fail")   

#02
balance=10000
attempt=0
print("balance = 10000")
correct_pin="1234"
while attempt <3:
    pin = input("Enter your correct pin :")
    if pin == correct_pin:
        print("Pin accepted.")

        amount=float(input("enter the amount :"))
        if amount > balance:
            print("Less balance.")
        elif balance - amount < 500:
            print("Remain should be Rs.500.00")
        else:
            balance -= amount
            print("Withdrawal is done, remain is Rs",balance)
        break
    else:
        attempt += 1
        print(f"Incorrect PIN. Attempts left: {3 - attempt}")
        print("-" * 30)
if attempt == 3:
    print("Card blocked. Too many incorrect attempts.")

#03
total=0
disc=0
tootal1=0
final_amount = 0
for i in range(1,6):
    price= float(input(f"Enter your price of item {i} :"))
    quantity=int(input(f"ener the quantity of item {i} :"))
    total1=price*quantity
    total +=total1 
    
    if total > 10000:
        disc = total*0.25
    elif 5000 <= total <= 10000:
        disc= total*0.15
    else:
        disc=0
    final_amount = total-disc
print("Total amount is Rs.",total)
print("discount is Rs.",disc)
    
print("Final amount is Rs.",final_amount)        

#04
balance = 0
print("Enter positive numbers for deposits, negative for withdrawals and 0 to stop.")

while True:
    amount = float(input("Enter amount: "))

    if amount == 0:
        break
    balance += amount
print(f"Final Balance: Rs{balance:.2f}")

if balance < 0:
    print("Account Status: Overdrawn")
else:
    print("Account Status: Active")


#05
total=0
total_usage=0
for i in range(1,5):
    unit=int(input(f"enter the units for month {i} :"))
    total_usage += unit 
    if total_usage <= 100  :
        total= total_usage*10
    elif total_usage<=200:
        total = 1000 + (total_usage-100)*15
    else:
        total= 2500 +(total_usage-200)*20

print("Total usage is ",total_usage)        
print("Total bill is Rs.",total)

if total_usage > 400:
    print("High usage",)
else:
    print("middle usage")

#06
stock=0
for i in range(1,7):
    product=float(input(f"Enter stock quantities for {i} product"))
    stock += product
if stock < 10:
    print("Low stock")
elif stock <= 50:
    print("Normal stock")
else:
    print("High stock")
    
#07
high_count = 0
normal_count = 0
low_count = 0

print("Enter temperatures (Enter -1 to stop):")

while True:
    temp = float(input("Enter temperature: "))
    
    if temp == -1:
        break
    
    if temp > 35:
        high_count += 1
    
    elif temp >= 20 and temp <= 35:
        normal_count += 1
    
    else:
        low_count += 1

print("Number of high temperatures (>35):", high_count)
print("Number of normal temperatures (20-35):", normal_count)
print("Number of low temperatures (<20):", low_count)


#08
total_salary_payout = 0
total_bonus_given = 0

for i in range(5):
    salary = float(input(f"Enter salary for employee {i+1}: "))
    
    if salary >= 100000:
        bonus = salary * 0.20  
    elif salary >= 50000:
        bonus = salary * 0.10  
    else:
        bonus = salary * 0.05  
        
    payout = salary + bonus
    total_bonus_given += bonus
    total_salary_payout += payout


print("\n--------------------------------------")
print(f"Total Bonus Given  : Rs. {total_bonus_given:.2f}")
print(f"Total Salary Payout: Rs. {total_salary_payout:.2f}")
print("--------------------------------------")       
        
        
    
    
    
        
       
        
    
    
