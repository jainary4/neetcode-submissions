class Solution:
    def explore(self,grid,r,c,visited):
        # first base case is to make sure r and c are properly bounded if not we return false we only want to explore land which is in the bounds of the grid and only nodes that are not visited. 
        if r<0 or r>=len(grid):
            return False
        if c<0 or c>=len(grid[0]):
            return False
        if (r,c) in visited:
            return False
        if grid[r][c]=="0":
            return False # we only want to explore land

        visited.add((r,c))
        
        self.explore(grid,r-1,c,visited)
        self.explore(grid,r+1,c,visited)
        self.explore(grid,r,c-1,visited)
        self.explore(grid,r,c+1,visited)
        return True # if all the 4 neighbours are visited and we have only visited non visited land nodes then we ahve explored the island we can update the count by 1 in the main function 
    def numIslands(self, grid: List[List[str]]) -> int:
        visited= set()
        count=0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                # we call explore here that will explore the islands 
               if  self.explore(grid,r,c,visited)==True:
                count+=1
        
        return count
        
    

        