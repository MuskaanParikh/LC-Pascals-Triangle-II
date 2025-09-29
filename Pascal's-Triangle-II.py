class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        result = [[1]] 
        for i in range(2, rowIndex+2):
            row = [1]
            for ii in range(1, i):
                if ii == i-1: 
                    row.append(1)
                else: 
                    row.append(result[len(result) -1][ii-1] + result[len(result) -1][ii])
        
            result.append(row)
        return result[len(result)-1]