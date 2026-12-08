num = 5783
n = num
while n > 0:
     last_digit = n%10
     n=n//10
     print(last_digit)


num = 5783
n = num
divisor = 10**(len(str(n))-1)
while divisor > 0:
    first_digit = n//divisor
    n = n%divisor
    divisor = divisor//10
    print(first_digit)

