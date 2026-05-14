import math
n=int(input("enter n value"))
if n<0:
    print("Negative numbers are not perfect square")
else:
    root=math.isqrt(n)
    if root*root == n:
        print(n,"is a perfect square")
    else:
        print(n," is not a perfect square")