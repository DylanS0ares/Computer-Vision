import numpy as np

matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])

print(matrix,'\n')

print(np.shape(matrix))

resultado = np.clip(matrix,1,7)

print(resultado)

media = np.mean(matrix)
print(media)

print(matrix[1,1])

