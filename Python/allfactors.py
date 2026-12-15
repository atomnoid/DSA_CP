#brute force method
# n = int(input("enter your number"))
# num=n
# result = []

# for i in range(1, num+1):
#     if num%i==0:
#         result.append(i)
# print(result)


#optimal approach
# n = int(input("enter your number"))
# num = n
# result = []

# for i in range(1,(n//2)+1):
#     if num%i==0:
#         result.append(i)
# result.append(n)
# print(result)

#sum 3

n = int(input("enter your number"))
num = n
result = []
for i in range(1, (n//2)+1):
    if num%i==0:
        result.append(i)
result.append(num)
print(result)