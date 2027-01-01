class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''the logic for this problem is to use backtrack and to brute force through all the squares and check if the letters of our target word are in it or not say for CAT we want to find the square that has C once we find that we want to run DFS from it basically going to the neighbouring squares of C to find A and then to find T if we can find all the letters of the word we have a possible answer on the gird if not we will move to the next occurance of the first letter and run DFS with backtracking until we explore all the grids and have no path that gives us the word'''
        row= len(board)
        col= len(board[0])
        visited= set()
        def dfs(r,c,i)->bool:
            if i==len(word):
                return True 
            if r<0 or r>= len(board):
                return False
            if c<0 or c>=len(board[0]):
                return False
            if word[i]!= board[r][c]:
                return False # we want to only explore neighbours when the current letter at index i in word matches our word in the gird at r and c 
            if (r,c) in visited:
                return False # we dont want to explore already visited neightbours
             # if we are at past the len(word) we have found all the characters and we can return true that there is a path that has the word
            visited.add((r,c))
            result= dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c-1,i+1) or dfs(r,c+1,i+1)
            # after are done exploring this path we will return the result and we backtrack by removing the (r,c) from visited
            visited.remove((r,c))
            return result
        
        for r in range(row):
            for c in range(col):
                if dfs(r,c,0)==True:
                    return True
        return False
        