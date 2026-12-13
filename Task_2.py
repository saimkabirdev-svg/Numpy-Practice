import numpy as np

arr1 = np.array([5,9,7,1,3,9])

arr2 = np.array([[5,8,8,4,6,8],
                 [8,5,7,9,2,4],
                 [7,9,4,1,3,9]])

print(arr1[2])
print(arr2[2][1])

print(arr2[1,:])
print(arr2[:,3])

print(arr1[-2])
print(arr2[-1][-3])

print(arr1[1:5])
print(arr1[2:6])
print(arr2[0:2,0:5])