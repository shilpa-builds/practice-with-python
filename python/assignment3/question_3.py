#wap to take a number and print sum of digit

num = int(input("Enter a number: "))
sum=0
while(num != 0):
    digit = num % 10
    sum = sum + digit
    num = num // 10
print("sum of the number is:", sum)
