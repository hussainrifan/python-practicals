# student={"name":"rifan","age":21}
# for key,values in student.items():
#     print(key)
#     print(values)


# student["age"]=22
# print(student)

marks = {
    "Rifan": 45,
    "Arun": 78,
    "Rahul": 38,
    "Akhil": 90
}

for key,value in marks.items():
    if value<50:
        value+=5
        print(key)
        print(value)


dit={x:y+5 for x,y in marks.items()}
print(dit)

for values in marks.values():
    print(values)

for key in marks.keys():
    print(key)



num=[10,20,30,40,50,10,20]

numdit={x:num.count(x) for x in num}
print(numdit)

abc="rifan"

print(abc.startswith("r"))


# def printnumbers(values):
#     if values==10:
#         return 
    
#     print(values)
#     printnumbers(values+1)



# printnumbers(1)


def numbers():
    yield 1
    yield 2
    yield 3

gen = numbers()

print(next(gen))
print(next(gen))
print(next(gen))









