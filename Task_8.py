import numpy as np

arr1 = np.array([[1, 2],
              [3, 4]])

arr2  = np.array([[5, 6],
              [7, 8]])

print(arr1)
print(arr2)

print("----------------")

result_array = np.matmul(arr1,arr2)
print(result_array)

print("----------------")

print("Result array shape : ", result_array.shape)

print("----------------")

dot_product = np.dot(arr1,arr2)
print("Dot product of both arrays : ", dot_product)

print("----------------")

det = np.linalg.det(arr1)
print("Determinant : ", det)

print("----------------")

inverse = np.linalg.inv(arr1)
print("Inverse = ", inverse)

print("----------------")

