# Question 2: write a program to check a number is palindrome or not
num = int(input("Enter a number: "))
original = num
reverse = 0
while(num != 0):
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10
print("Reverse of the number is:", reverse)

if(reverse == original):
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")
