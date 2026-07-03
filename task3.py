
# Armstrong
num=int(input("Enter the number:"))
i=num
length=len(str(num))
sum=0
while i>0:
    digit=num%10
    sum+=digit**length
    i//=10
if num==i:
    print(num,"is an armstrong number")
else:
    print(num,"is not a armstrong number")


# palindrom
s = input("Enter your string: ")
reversed_st = ""
i = len(s) - 1
while i >= 0:
    reversed_st += s[i]
    i -= 1
if s == reversed_st:
    print(reversed_st, "is palindrome")
else:
    print(reversed_st, "is not palindrome")



# calculate upper&lower
s=input("Enter your string:")
uppercase=0
lowercase=0
for i in s:
    if i.isupper():
        uppercase+=1
    elif i.islower():
        lowercase+=1
print("lowercase letters:",lowercase)
print("uppercase letters:",uppercase)



# Vowels
s=input("Enter the string:")
count=0
for i in s:
    if i in  'aeiouAEIOU':
        count += 1
print(" number of vowels are:",count)


# largest&smallest num
numbers =list(map(int, input("Enter numbers: ").split()))
largest = numbers[0]
smallest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
print("Largest number:", largest)
print("Smallest number:", smallest)



# positive,negative&zeros
num=int(input("Enter the Number:"))
if num >0:
    print(num,"is positive number")
elif num<0:
    print(num,"is negative number")
elif num==0:
    print(num,"is Zero")


# list reverse order
fruit=['apple','banana','orange','grape']
for i in range(len(fruit)-1,-1,-1):
    print(fruit[i])



# reverse number
n=10
for i in range(n,0,-1):
    print(i)


# commen list elements
list1=['apple','orenge','banana','soap']
list2=['paste','brush','soap']
for i in list1:
    for j in list2:
        i == j
print(j)


# sum ofodd&even num
numbers = [10, 15, 8, 21, 6, 13, 4, 9]
even_sum = 0
odd_sum = 0
for num in numbers:
    if num % 2 == 0:
        print("even numbers:",num)
        even_sum += num
    else:
        print("odd numbers:",num)
        odd_sum += num       
print("Sum of even numbers:", even_sum)
print("Sum of odd numbers:", odd_sum)