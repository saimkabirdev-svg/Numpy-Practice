import numpy as np

arr1 = np.array([2,8,9,4,7,6,1,4,8,6,5,8])
arr2 = np.array([[8,8,4,9,7,4,5,6,9,8,2,6,5,8],
        [3,6,5,7,9,5,1,4,5,6,9,8,5,7]])

arr3 = arr1.reshape(3,4)
print(arr3)

arr4 = arr2.flatten()
print(arr4)

arr5 = arr2.ravel()
print(arr5)

arr6 = arr2.transpose()
print (arr6)

arr7 = np.array([5,8,9,6,7])
arr8 = np.array([3,4,2,4,8])

arr9 = np.concatenate((arr7, arr8))
print(arr9)

arr10 = ([1,2],
         [3,4])
arr11 = ([5,6],
         [7,8])

arr12 = np.vstack((arr10,arr11))
print(arr12)

arr13 = np.hstack((arr10,arr11))
print(arr13)