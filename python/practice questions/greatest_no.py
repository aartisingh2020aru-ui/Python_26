# user1 = int(input("enter first number:"))
# user2 = int(input("enter second number"))
# user3 = int(input("enter last number"))

# temp = 0
# if user1<user2 :
#     temp = user2 
# else:
#     temp = user1

# if temp<user3:
#     print(user3)
# else:
#     print("gretest number between",user1,user2,user3, "is:",temp)


n1 = 4
n2 = 5
n3 = 8
temp = 0
if n1<n2:
    temp = n2
else:
    temp = n1

if temp<n3 :
    print("this is the largest number between:", n1,n2,n3,"is:",n3)
else:
    print("this is the largest number between:", n1,n2,n3,"is:",temp)