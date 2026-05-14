# n = int(input("Enter a number: "))
# sum = 0
# for i in str(n):       
#     sum += int(i)  
# print("Sum of the digits is", sum)


n = int(input("Enter a number: "))
sum=0
digit=0
while n>0:
    digit=n%10
    n/=10
    sum+=digit

print(sum)