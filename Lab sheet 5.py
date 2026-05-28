#01-a
#iniation
i=0
#codition inside the brackets
while (i <= 10):
    #body
    print (i)
    #update incre or decre
    i=i+1       
#01-b
i = 10  
while i >= 0:
    print(i)
    i = i - 1
#02 sum of numbers from 1 to 10
i = 1
total = 0
while i<=10:
    total =total +i
    i=i+1
print("sum",total)

#03 print the multiplication table of 5
i=1
while i<=10:
    print(f"5*{i} = {5*i}")
    i += 1

#04 countdown from a number entered by the user
i = int(input("enter a number:"))
while i >= 0:
    print(i)
    i=i-1

#05 input 5 numbers and display their total
count = 1
total = 0
while count <= 5:
    num  = int(input(f"enter the num {count}:"))
    total = total + num
    count = count + 1
print("sum",total)     


#06
count = 1
total = 0
while count <= 10:
    mark = int(input(f"enter the mark {count}:"))
    total = total + mark
    count = count + 1
avg = total/10
print("Total marks:",total)
print("Average mark:",avg)
if avg < 50:
    print("Fail")
else:
    print("Pass")

#07
count = 0
largest = None

while count < 3:
    num = float(input(f"Enter number {count+1}: "))
    
    if largest is None or num > largest:
        largest = num
    count += 1
print("The largest number is:", largest)    

#08
while True:
    text=input("enter something,type stop to exit")
    
    if text == "stop":
        break
    print("hello")


#09
while True :
    num=int(input("enter num or -1 to stop"))
    if num == -1:
        break
    if num%2 == 0 :
        print("It is a even number")
    else :
        print("It is an odd number")
   

#10
num = int(input("Enter a number: "))
factorial = 1
i = 1

while i <= num:
    factorial = factorial * i
    i = i + 1  

print(f"The factorial of {num} is {factorial}")

#Fibonacci Sequence
a, b = 0, 1
count = 0
while count < 10:
    print(a, end=" ")
    a, b = b, a + b
    count += 1

print()






