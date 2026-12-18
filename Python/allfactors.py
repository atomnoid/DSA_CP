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

# n = int(input("enter your number"))
# num = n
# result = []
# for i in range(1, (n//2)+1):
#     if num%i==0:
#         result.append(i)
# result.append(num)
# print(result)

# from math import sqrt
# n = int(input("enter your number"))
# num = n
# result = []

# for i in range(1, int(sqrt(num))+1):
#     if num%i==0:
#         result.append(i)
#         if num//i!=i:
#             result.append(num//i)
# result.sort()
# print(result)





# from math import sqrt
# n = int(input("enter the number"))
# num = n
# result = []

# for i in range (1, int(sqrt(num))+1):
#     if num%i==0:
#         result.append(i)
#         if num//i !=i:
#             result.append(num//i)
# result.sort()
# print(result)


from math import sqrt

n = int(input("enter the number"))
num = n
nod = len(str(num))
result = []

for i in range (1, int(sqrt(num))+1):
    if num%i==0:
        result.append(i)
        if num//i !=i:
            result.append(num//i)
result.sort()
print(result)