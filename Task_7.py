import numpy as np

arr1 = np.random.randint(1,100,size = 5)
print(arr1)

print("---------")

np.random.seed(40)
arr2 = np.random.randint(1,100, size = (5,5))
print(arr2)

print("---------")

arr3 = np.random.rand(5)
print(arr3)

print("---------")

arr4 = np.random.uniform(1,100, size=5)
print(arr4)

print("---------")

arr5 = np.array([10,20,np.nan,40,50,60,np.nan])
print(arr5)

print("---------")
print("Missing Elements is previous array")

missing = np.isnan(arr5)
print(missing)

print("---------")

count = np.sum(missing)
print(count)

print("---------")

valid_values = arr5[~np.isnan(arr5)]
print(valid_values)

print("---------")

print(np.nanmean(arr5))

