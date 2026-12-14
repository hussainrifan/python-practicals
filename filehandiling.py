f1= open("f1.py","r")

data=f1.read()
print(data)

f1.close()

# f2 = open("f1.py","w")

# f2.write("hey")

# f3=open("f1.py","a")
# f3.write("python")

# f3.close()

# f4=open("f1.py","r+")
# f4.write("writing")
# data=f4.read()
# print(data)
# f4.close()

f5=open("f1.py","r")
line=f5.readline()
print(line)
print(line)

f6=open("students.csv","r")
import csv
with open ("students.csv","r") as f: 
    reader=csv.reader(f)
    for row in reader:
        print(row)


f7=open("weights.csv","w")
data = [["name","weights"],
        ["rifan",74],
        ["abc",56]]

with open("weights.csv","w",newline="") as f:
    writer=csv.writer(f)
    writer.writerows(data)
    
















