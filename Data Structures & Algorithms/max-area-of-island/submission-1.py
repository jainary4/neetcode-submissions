class Solution:
    def explore(self,grid,r,c,visited):
        if r<0 or r>=len(grid):
            return 0
        if c<0 or c>= len(grid[0]):
            return 0
        
        if grid[r][c]==0:
            return 0
        if (r,c) in visited:
            return 0
        
        visited.add((r,c))
        count=1
        count+=self.explore(grid,r+1,c,visited)
        count+=self.explore(grid,r-1,c,visited)
        count+=self.explore(grid,r,c-1,visited)
        count+=self.explore(grid,r,c+1,visited)
        return count
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited= set()
        maximum= float("-inf")
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                count = self.explore(grid,r,c,visited)
                if count > maximum:
                    maximum= count
        return maximum
    
        