class Solution:
    def dfs(self,current,stack,visited,adj):
        visited[current] = 1
        for adjnode in adj[current]:
            if visited[adjnode]==0:
                self.dfs(adjnode,stack,visited,adj)
        stack.append(current)
        
    def topoSort(self, adj: list[list[int]]) -> list[int]:
        # code here
        
        visited = [0] * len(adj)
        stack = []
        for i in range(0,len(adj)):
            if visited[i] == 0:
                self.dfs(i,stack,visited,adj)
                
        return stack[::-1]
                
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna