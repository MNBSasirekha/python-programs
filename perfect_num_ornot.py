n=int(input("enter n value"))
sum=0
if n<0:
    print("negative numbers are not perfect squares")
else:
    for i in range(1,n):
        if n%i==0:
            sum+=i
if sum==n:
    print(n,"is a perfect number")
else:
    print(n,"is not a perfect square")
    

