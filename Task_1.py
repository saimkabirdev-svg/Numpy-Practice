import numpy as np

arr1 = np.array([10,20,30]) 

arr2 = np.array([[10,20,30],
                [50,60,70]])

arr3 = np.array([[10,20,30],
                [50,60,70],
                [80,90,100]])

arr4 = np.zeros(5)
arr5 = np.ones((2,3))
arr6 = np.arange(1,11,2)
arr7 = np.linspace(1,11,5)

print(arr3.ndim)
print(arr3.shape)
print(arr2.size)
print(arr1.dtype)