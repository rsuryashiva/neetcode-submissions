class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        for i in range(m):
            print(matrix[i][0])
        
        l=0
        h=m-1
        row=0
        while l<=h:
            m=(l+h)//2
            if matrix[m][0] == target:
                return True
            elif matrix[m][0] < target:
                l=m+1
            else:
                h=m-1
        row = h
        l=0
        h=n-1
        while l<=h:
            m=(l+h)//2
            if matrix[row][m] == target:
                return True
            elif matrix[row][m] < target:
                l=m+1
            else:
                h=m-1


        return False


        