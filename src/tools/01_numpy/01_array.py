import numpy as np

a = np.array([1, 2, 3, 4, 5])
print("Array is: ", a)

b = a[3:]
print("Slice array is: ", b)

# Slice an array return an object that refers to the original array instead of coping in the new list
b[0] = 40
print("Array is: ", a)

# Multi-dimension array
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

# In the array you can access the an element from multi-dimension array directly by "," separation
num = arr[2, 0]  # -> 9
print("Element is: ", num)

# Array attributes:

# 1. ndim: Tells the number of dimension of an array
print("Dimension of the array is: ", arr.ndim)  # 2

# 2. shape: Tells about the number of element in each dimensions
print("Shape of the array is: ", arr.shape)  # (3, 4)

# 3. size: Tells about the total number of element in an array
print("Size of the array is: ", arr.size)


# 🟡 How to create basic array

# 1. np.zeros(): Create an array with zero elements, "shape" tells about the size of the array and "dtype" tells about the type of the array elements by default element type are "float"
zero_arr = np.zeros(shape=(3, 4), dtype=float)
print("Zero array is: ", zero_arr)

# 2. np.ones(): Create an array with one elements
one_arr = np.ones(shape=(2, 4), dtype=np.int16)
print("One array is: ", one_arr)


# 3. np.empty(): Create an with initial random content, the reason to use empty over zeros is speed
empty_arr = np.empty(shape=(2, 4))
print("Empty array is: ", empty_arr)

# 4. np.arange(): Use to create an array with a range of elements
arange_arr = np.arange(2, 9, 2)
print("Arange array is: ", arange_arr)


# 🟡 Adding, removing, and shorting elements

# 🟡 Axis tells NumPy which number in the shape to remove, for example, in shape (2, 3), axis=0 removes the 2 and gives 3 answers (one for each column), and axis=1 removes the 3 and gives 2 answers (one for each row).

# 1. sorting:
array = np.array([2, 1, 3, 4, 5, 10, 15, 7, 6])
print("Sorted array is: ", np.sort(array))

two_d_array = np.array([[3, 20, 1, 4], [8, 6, 7, 5]])
print("2d sorted array is: ", np.sort(two_d_array, axis=0))
