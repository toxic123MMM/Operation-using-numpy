import numpy as np

arr = np.linspace(0, 9, 10, dtype=int)

print("Original array:")
print(arr)

new_arr = np.where(arr % 2 != 0, -1, arr)

print("\nArray after replacing odd numbers with -1:")
print(new_arr)

arr_2d = arr.reshape(2, 5)

print("\n2D array:")
print(arr_2d)

even_sum = np.sum(arr[arr % 2 == 0])

print("\nSum of even elements:")
print(even_sum)