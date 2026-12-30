from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        '''since we need to find the mnimum time till all the fruits are rotten we need to use multi source BFS we will populate the queue will all the queue with all the rotten fruit positions and run BFS on all of them simultaneously we will also keep a track of fresh for early return if fresh==0 we return '''
        queue= deque()
        row= len(grid)
        col= len(grid[0])
        fresh=0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==2:
                    queue.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        
        if fresh==0:
            return 0 
        
        #now we have a queue filled with rotten fruit positions we need to run BFS on it
        directions= ((-1,0),(1,0),(0,1),(0,-1))
        minutes=0
        while len(queue)>0 and fresh>0:
            for _ in range(len(queue)):
                r,c= queue.popleft()
                # we will find the neighbours
                for dr,dc in directions:
                    nei_r,nei_c= r+dr,c+dc
                    if 0<=nei_r <row and 0<=nei_c<col and grid[nei_r][nei_c]==1:
                        grid[nei_r][nei_c]=2
                        fresh=fresh-1
                        queue.append((nei_r,nei_c))

            minutes=minutes+1
        
        if fresh==0:
            return minutes
        else:
            return -1



        