class Solution:
    def explore(self,board,r,c,visited):
        if r<0 or r>=len(board):
            return
        if c<0 or c>=len(board[0]):
            return 
        if (r,c) in visited:
            return 
        if board[r][c]=="X":
            return 
        visited.add((r,c))
        self.explore(board,r+1,c,visited)
        self.explore(board,r-1,c,visited)
        self.explore(board,r,c-1,visited)
        self.explore(board,r,c+1,visited)
    
    def solve(self, board: List[List[str]]) -> None:
        visited=set()
        row= len(board)
        col= len(board[0])
        for r in range(row):
            if board[r][0]=="O":
                self.explore(board,r,0,visited)
            if board[r][col-1]=="O":
                self.explore(board,r,col-1,visited)
        
        for c in range(col):
            if board[0][c]=="O":
                self.explore(board,0,c,visited)
            if board[row-1][c]=="O":
                self.explore(board,row-1,c,visited)
        
        for r in range(row):
            for c in range(col):
                if board[r][c]=="O" and (r,c) not in visited:
                    board[r][c]="X"
        