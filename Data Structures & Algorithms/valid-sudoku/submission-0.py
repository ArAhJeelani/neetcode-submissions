class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        hashmapV = defaultdict(set)
        hashmapD = defaultdict(set) 
        count = 0   
        for row in range(len(board)):
            rows = [element for element in board[row] if element !=   "."]
            if len(set(rows)) < len(rows):
                return False
            for columns in range(len(board)):
                if board[columns][row] == ".":
                   continue
                if (board[columns][row] in hashmapV[row] or
                   board[columns][row] in hashmapD[(columns // 3, row // 3)]):
                    return False
                else:
                    hashmapV[row].add(board[columns][row])
                    hashmapD[(columns // 3, row // 3)].add(board[columns][row])
        return True
        



