numbers = [1, 2, 3, 4, 5, 6, 8]


# def add(numbers):
#     sum=0
#     for i in numbers:
#         sum=sum+i

#     return sum



# print(add(numbers))

def odd(numbers):
    temp=[]
    for i in numbers:
        if i%2 !=0:
    
            temp.append(i)

    return(temp)

print(odd(numbers))
#List Comprehension
def even(numbers):
    temp=[i*2 for i in numbers if i % 2== 0]
    

   

    return(temp)

print(even(numbers))

name="rifan"

dd=[i for i in name if i!="a" ]
print(dd)


list1=[1,2,3,4,5]
list2=[1,2,3,4,5]

list2.extend(list1)

print(list2)

print(list2.pop())

print(list2[0:2])









     

