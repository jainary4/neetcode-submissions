class Solution:
    def Adjacencylist(self,num,prereq):
        graph:dict[int,list[int]]= {i:[] for i in range(num)}
        for l in prereq:
            graph[l[1]].append(l[0])
        
        return graph
    def has_cycle(self,graph,node,state):
        if state[node]==1:
            return True
        if state[node]==2:
            return False
        
        state[node]=1
        for neighbour in graph[node]:
            if self.has_cycle(graph,neighbour,state)==True:
                return True
        
        state[node]=2
        return False 

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph= self.Adjacencylist(numCourses,prerequisites)
        state=[0]*numCourses
        for node in graph:
            if state[node]==0: # we only want to test for unvisited nodes if they are in a cycle or not
                if self.has_cycle(graph,node,state)==True:
                    return False
        return True

    
        