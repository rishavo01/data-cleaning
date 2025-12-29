import numpy as np

# print(np.__version__)
# array = np.array([1,2,3,4,5])

# array = array * 2;

# print(array)

# array = np.array("A")
# array = np.array(["A","B"])
# array = np.array([[1,2,3],
#                   [4,5,6]])

array = np.array([[[1,2,3,4],
                   [4,5,4,5],
                   [6,7,8,9]]])

# print(array.shape)
# print(array.ndim)

print(array[0,2,3] + array[0,2,1] + array[0,2,0] + array[0,0,2] + array[0,1,1] + array[0,0,2] + array[0,0,1] + array[0,0,0] + array[0,1,2] + array[0,2,1])  
# => this know as chain indexing.



