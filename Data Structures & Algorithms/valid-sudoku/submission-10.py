class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_seen = defaultdict(set)
        col_seen = defaultdict(set)
        square_seen = defaultdict(set)

        for row in range(9):
            for col in range(9):
                value = board[row][col]
                if value == ".":
                    continue
                if value in row_seen[row] or value in col_seen[col] or value in square_seen[row//3,col//3]:
                    return False
                
                row_seen[row].add(value)
                col_seen[col].add(value)
                square_seen[row//3,col//3].add(value)
                
        

        return True