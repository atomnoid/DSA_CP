# n = int(input("enter number to check if its palindrome"))
# num = n
# result = 0

# while num>0:
#     last_digit = num%10
#     result = (result*10)+last_digit
#     num = num//10
# if n==result:
#     print("number is a palindrome")
# else:
#     print("the number is not a palindrome")



n = int(input("enter your num"))
num = n
result = 0

while num>0:
    ld = num%10
    result = (result*10) + ld
    num = num//10
if n == result:
    print("the number is palindrome")
else:
    print("it is not palindrome")