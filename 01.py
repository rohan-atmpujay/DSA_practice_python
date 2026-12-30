# Extract numbers
number = 123321
new_num = 0

while number > 0:
    digit = number % 10
    new_num = (new_num * 10) + digit
    number = number // 10

print(new_num)