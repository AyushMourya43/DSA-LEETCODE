class Solution(object):
    def rotate(self, matrix):

        result = []

        #  Transpose
        for i in range(len(matrix[0])):
            row = []
            for j in range(len(matrix)):
                row.append(matrix[j][i])
            result.append(row)

        #  Reverse each row
        for i in range(len(result)):
            result[i].reverse()

        # Update original matrix
        for i in range(len(matrix)):
            matrix[i] = result[i]