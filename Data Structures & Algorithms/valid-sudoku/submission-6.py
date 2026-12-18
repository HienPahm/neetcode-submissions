class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # First, lets try to check the rows
        for row in board : 
            countHash = {}
            for num in row :
                countHash[num] = countHash.get(num, 0) + 1
                if num != "." and countHash[num] >= 2 :
                    return False

        # Secondly, we check the columns
        for i in range(len(board)) :
            countHash = {}
            for j in range(len(board)) :
                key = board[j][i]
                countHash[key] = countHash.get(key, 0) + 1
                if key != "." and countHash[key] >= 2:
                    return False

        # Finally, we check the boxes
        positions = [[0,0], [0,3], [0,6], [3,0], [3,3], [3,6], [6,0], [6,3], [6,6]]

        for position in positions :
            rowPosition = position[0]
            columnPosition = position[1]
            countHash = {}
            for i in range(3) :
                for j in range(3) :
                    key = board[rowPosition + i][columnPosition + j]
                    countHash[key] = countHash.get(key, 0) + 1
                    if key != "." and countHash[key] >= 2:
                        return False
                

        return True
