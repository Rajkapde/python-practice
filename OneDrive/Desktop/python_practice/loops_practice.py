# Python Loops Practice 

# print numbers from 1 to 10
for i in range(1,11):
    print("Number:", i)
    
# print even numbers from 1 to 20
for i in range(1,21):
    if i % 2==0:
        print("Even Number:",i)
    
# calculate sum of numbers from  1 to 10
total=0
for i in range(1,11):
    total=total + i
print('Total sum:', total)

# print multiplication table of 5
for i in range(1,11):
    print("5 x",i,"=", 5*i)
    
# Factorial of number 
num=5
fact=1
 
for i in range(1,num+1):
    fact=fact * i
    
print("Factorial:",fact)

# While loop 
i=1
while i <=5:
    print("Count:",i)
    i += 1
    
# loop through a list
numbers=[10,20,30,40]

for n in numbers:
    print("Number:", n)