import numpy as np

rng = np.random.default_rng(42)

number_of_houses = 100

area = rng.integers(800,3001, number_of_houses)
bedrooms = rng.integers(1,6,number_of_houses)
bathrooms = rng.integers(1,5, number_of_houses) 
house_age = rng.integers(1,41, number_of_houses)

X = np.column_stack((area, bedrooms, bathrooms, house_age)).astype(float)

