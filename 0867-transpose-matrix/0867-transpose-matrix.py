class Solution(object):
    def transpose(self, matrix):
        
        result = []

        for i in range(len(matrix[0])):
            row = []
            for j in range(len(matrix)):
                row.append(matrix[j][i])
            result.append(row)
        return result    