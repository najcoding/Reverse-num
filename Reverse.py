num = int(input("Please enter a number"))
count = 0 + 1
temp = num
while temp >= 0:
    digit = temp % 10
    count += 1
print( "num is", count)