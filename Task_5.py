import numpy as np

arr1 = np.array([[10, 20, 30],
                 [40, 50, 60]])

arr2 = np.array([1, 2, 3])

arr3 = arr1 + arr2
print(arr3)

arr4 = np.array([[10],
                 [20],
                 [30]])

arr5 = np.array([1, 2, 3])

arr6 = arr4 + arr5
print(arr6)

arr7 = np.array([10, 20, 30, 40, 50])

arr8 = arr7[arr7>25]
print(arr8)

arr9 = arr7[(arr7<25) & (arr7>10)]
print(arr9)

condition = arr7 > 25
print(condition)

print(arr7[[0,2,4]])
print(arr1[[1,0],[2,2]])