class Solution:
    def explore(self,heights,r,c,visited):
     
        if (r,c) in visited:
            return 
        
        visited.add((r,c))
        directions= ((1,0),(-1,0),(0,1),(0,-1))
        for dr,dc in directions:
            nr,nc= r+dr,c+dc
            if 0 <= nr < len(heights) and 0 <= nc < len(heights[0]):
                if heights[nr][nc]>=heights[r][c]:
                    self.explore(heights,nr,nc,visited)
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''the logic to this problem is to reverse our dfs traversal we will travel from ocean nodes and will go inwards on the path following the height rule the logic is that if the reverse path exists the forward path from A->B will exist that will give us all the cells where water flows from the cell to the oceans. '''
        # we will need to run the explore function on all the cells along the ocean 
        atlantic_visited= set()
        pacific_visited= set()
        if not heights or not heights[0]:
            return []
        
        row= len(heights)
        col= len(heights[0])
        for c in range(col):
            # pacific is r=0 and c and c=0 and r
            self.explore(heights,0,c,pacific_visited)
            self.explore(heights,row-1,c,atlantic_visited)
        
        for r in range(row):
            self.explore(heights,r,0,pacific_visited)
            self.explore(heights,r,col-1,atlantic_visited)
        
        visited=[]
        for r in range(row):
            for c in range(col):
                if (r,c) in pacific_visited and (r,c) in atlantic_visited:
                    visited.append([r,c])
        

        return visited



        