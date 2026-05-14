# for i in range(1,6):
#     print(i)
# print("\n")

# for i in range(10):
#     print(i)
# print("\n")

# l=[33,67,87,90]
# for i in l:
#     print(i)
# print("\n")

# s="M N B Sasirekha"
# for ch in s:
#     print(ch, end=" ")
# print("\n")

# n=5
# for i in range(1,n):
#     print(i)
# print("\n")
# for i in range(1,5):
#     for j in range(1, i+1):
#         print(j,end =" ")
#     print()

# print("\n")
# for i in range(1,5):
#     for j in range(1, i+1):
#         print(i,end =" ")
#     print()  
#  
#output : 1
#        2 2
#        3 3 3 
#        4 4 4 4

# n=5
# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
# print("\n")

c=1
for i in range(1,5):
    for i in range(1,i+1):
        print(c, end=" ")
        c+=1
    print()
