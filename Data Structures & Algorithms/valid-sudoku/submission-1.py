class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        from collections import defaultdict
        hashmapV = defaultdict(set)
        hashmapD = defaultdict(set)
        hashmapR = defaultdict(set)
        for row in range(9):
            for c in range(9):
                if board[row][c] == ".":
                    continue
                if (board[row][c] in hashmapR[row] or
                    board[row][c] in hashmapV[c] or
                    board[row][c] in hashmapD[(row // 3, c // 3)]):
                    return False
                else:
                    hashmapR[row].add(board[row][c])
                    hashmapV[c].add(board[row][c])
                    hashmapD[(row // 3, c // 3)].add(board[row][c])
        return True
