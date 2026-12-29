class Solution:
    def graph_maker(self,num,prereq):
        graph= {i:[] for i in range(num)}
        for l in prereq:
            graph[l[1]].append(l[0])
        
        return graph

    def cycle(self,graph,node,state,order):
        if state[node]==1:
            return True
        if state[node]==2:
            return False
        state[node]=1
        for neighbour in graph[node]:
            if self.cycle(graph,neighbour,state,order)==True:
                return True
        
        state[node]=2
        order.append(node)
        return False

    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph= self.graph_maker(numCourses,prerequisites)
        state= [0]*numCourses
        order=[]
        for node in graph:
            if state[node]==0:
                if self.cycle(graph,node,state,order)==True:
                    return []
        
        return order[::-1]