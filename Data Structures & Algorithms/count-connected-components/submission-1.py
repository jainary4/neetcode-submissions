from collections import defaultdict
class Solution:
    def Adjacencylist(self,edges,n):
        graph:dict[int,list[int]]={i:[] for i in range(n)}
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        
        return graph
    
    def explore(self,graph,node,visited):
        if node in visited:
            return False
        visited.add(node)
        for neighbour in graph[node]:
            self.explore(graph,neighbour,visited)

        # after  we have visited all unvisited neighbours we return true that all the unvisited neighbours of this node are visited
        return True
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # this is a problem of undirected graph we need to first convert the edges into an adjancency list and then we will count the number of components
    
        graph= self.Adjacencylist(edges,n)
        # now we have the adjacency list the logic here is to take each node in the adjacency list vist all its neighbours and add it to the count we will only visit un visited neighbours
        visited= set()
        count=0
        for node in graph:
            if self.explore(graph,node,visited)==True:
                count+=1
        
        return count


        