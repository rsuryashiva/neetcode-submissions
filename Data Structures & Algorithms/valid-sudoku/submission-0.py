class Solution:
    def isValidSudoku(self, b: List[List[str]]) -> bool:

        for x in range(9):
            col = set()
            for i in range(9):
                if b[i][x] not in col:
                    if b[i][x] != '.':
                        col.add(b[i][x])
                else:
                    return False
            row = set()
            for i in range(9):
                if b[x][i] not in row:
                    if b[x][i] != '.':
                        row.add(b[x][i])
                else:
                    return False
        for i in range (0,9,3):
                for j in range (0,9,3):
                    mat=set()
                    for p in range(i,i+3):
                        for q in range(j,j+3):
                            if b[p][q] != '.' and b[p][q] not in mat:
                                mat.add(b[p][q])
                            elif b[p][q] in mat:
                                return False
                        
        return True