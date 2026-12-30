# Count extracted digits

from math import *

num = 10
orignal = num 
count = 0

while num > 0:
    count += 1
    num = num // 10

# print(count)


# using log 10

log_count = 1 if orignal == 0 else floor(log10(abs(orignal))) + 1 

print("Loop count:", count)   
print("Log count:", log_count)