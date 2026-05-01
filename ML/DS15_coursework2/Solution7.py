
def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for i in range(n):
        matrix[i].reverse()
    return matrix

if __name__ == "__main__":
    mat1 = [[1,2,3],[4,5,6],[7,8,9]]
    print("Output:", rotate(mat1))  

    mat2 = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
    print("Output:", rotate(mat2))  
