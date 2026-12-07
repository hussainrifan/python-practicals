# n=int(input("enter a number"))

# if n%2==0: 
#     print("the number is even")
# else:
#     print("the number is odd")

# num=int(input("enter a number"))

# if num>=0:
#     print("the number is positive")
# else:
#     print("the number is negative")

# age=int(input("enter your age:"))

# if age>=18:
#     print("you can vote")
# else:
#     print("you cannot vote")

# a=int(input("enter number 1:"))
# b=int(input("enter number 2:"))

# if a>b:
#     print("number 1 is greater")
# elif a==b:
#     print("number is equal")
# else:
#     print("number 2 is greater")

# a=1
# b=[1,2,3,4,5]
# print("unmutable",b)
# b[0]=10
# print("unmutable",b)

# dictt={"name":"rifan","age":21}
# print(dictt)
aa=1
b=[0,1,2,3,4,5]
print("unmutable",b)
# print(b[0])

# for i in b:
#   print(i)
# bb=0

for i in range(len (b)): 
  if b[i]%2==0:
    print("even")
  elif b[i]== 0:
    print("it is not a number")
  else:
    print("odd")