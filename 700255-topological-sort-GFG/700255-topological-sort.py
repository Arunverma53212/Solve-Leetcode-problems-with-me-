from collections import deque
class Solution:
    def topoSort(self, adj: list[list[int]]) -> list[int]:
        # code here
        indegree = [0]*len(adj)
        
        for i in range(len(adj)):
            for node in adj[i]:
                indegree[node] += 1
            
        que = deque()
        result = []
        
        for i in range(len(indegree)):
            if indegree[i] == 0:
                que.append(i)
        
        while len(que)!=0:
            e = que.popleft()
            result.append(e)
            for adjnode in adj[e]:
                indegree[adjnode]-=1
                if indegree[adjnode]==0:
                    que.append(adjnode)
                    
        return result
                
            
                
                
        
        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna