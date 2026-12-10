class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res=[]
        while len(matrix):
            res+=matrix.pop(0) if matrix else []
            if matrix and matrix[0]:
                for i in range(len(matrix)-1):
                    res+=[matrix[i].pop()]
            res+=matrix.pop()[::-1] if matrix else []
            if matrix and matrix[0]:
                for i in range(len(matrix)-1,-1,-1):
                    res+=[matrix[i].pop(0)]
        return res
