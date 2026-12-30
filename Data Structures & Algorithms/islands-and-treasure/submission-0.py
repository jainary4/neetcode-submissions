from collections import deque
class Solution:
    INF= 2147483647

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ''' we solve this using BFS. we all the 0 locations to the queue and run BFS on all of them which reach INF and then update distance by one.'''
        if not grid or not grid[0]:
            return
        row= len(grid)
        col= len(grid[0])
        queue=deque()
        for r in range(row):
            for c in range(col):
                if grid[r][c]==0:
                    queue.append((r,c))
        
        directions= ((1,0),(-1,0),(0,1),(0,-1))
        while len(queue)>0:
            r,c= queue.popleft()
            for dr,dc in directions:
                nei_r,nei_c= r+dr,c+dc
                if 0<=nei_r<row and 0<=nei_c<col and grid[nei_r][nei_c]==self.INF:
                    grid[nei_r][nei_c]=grid[r][c]+1
                    queue.append((nei_r,nei_c))
                

        