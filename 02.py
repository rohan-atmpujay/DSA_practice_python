# Palindrome number

num = 10011

orignal = num

reversed_num = 0

while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num = num // 10

if reversed_num == orignal:
    print("Number is a Palindrome")
else:
    print("Number is not a Palindrome")