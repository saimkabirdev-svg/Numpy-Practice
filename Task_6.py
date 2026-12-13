import numpy as np

print("For 1D Array")
arr1 = np.array([10, 20, 30, 40, 50])

print("Mean : ", np.mean(arr1))
print("Median : ", np.median(arr1))
print("Standard Deviation : ", np.std(arr1))

print("For 2D Array")
arr2 = np.array([[10, 20, 30],
                [40, 50, 60]])

print("Mean : ", np.mean(arr2))
print("Median : ", np.median(arr2))
print("Standard Deviation : ", np.std(arr2))

print("Column Mean : ", np.mean(arr2,axis=0))
print("Row Mean : ", np.mean(arr2,axis=1))

print("Variance : ", np.var(arr1))

print("25th Percentile : ", np.percentile(arr1,25))
print("50th Percentile : ", np.percentile(arr1,50))
print("75th Percentile : ", np.percentile(arr1,75))

arr3 = np.array([50,30,40,20,10])
print("Ascending order : ",np.sort(arr3))
print("Descending order : ", np.sort(arr3)[::-1])

print("Indices for sorting : ", np.argsort(arr3))

print("Unique elements are ", np.unique(arr3)) 