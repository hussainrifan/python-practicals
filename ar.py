from optparse import Values

import numpy as np
num=[1,2,3,4,5]

ar=np.array(num)#coverting list to array
print(type(num))#to find the datatype
print(type(ar))

print(ar.ndim)#to identify dimenstion

arr1 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])#two dimenstional array

print(arr1)
print(arr1.ndim)

# ro create array with zeros
# arr2=np.zeros(len(arr1))
# print(arr2)

#two dimenstional
arr3=np.zeros((5,5))
print(arr3)
#three dimenstional
arr4=np.zeros((1,2,3))
print(arr4)

#creating array with ones
#one dimenstional
arr5=np.ones(5)
print(arr5)
#start stop step
arr6=np.arange(2,11,2)
print(arr6)

#start stop num
arr7=np.linspace(1,11,5)
print(arr7)

#limit,value
arr8=np.full(5,7)
print(arr8)

#arithematic operation

ex=np.array([1,2,3,4,5])
print(type(ex))
print(ex+5)
print(sum(ex))

ex1=np.array([10,20,30,100,50])
ex2=np.array([60,70,80,100,110])

#arithematic
print(ex1 + ex2)
print( ex1-ex2)
print(ex1/ex2)
print(ex1%ex2)

#comparison
print(ex1==ex2)
print(ex1!=ex2)

arr9=np.array([1,2,3,4,5])
arr10=arr9[(arr9==5)&(arr9!=9)]
print(arr10)
#aggregation operators
print(np.sum(arr9))
print(np.min(arr9))




