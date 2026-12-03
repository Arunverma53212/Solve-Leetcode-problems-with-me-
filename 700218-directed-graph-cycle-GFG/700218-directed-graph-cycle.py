class Solution:
    def dfs(self, i, adj, visited, path):
        visited[i] = 1
        path[i] = 1

        for adjnode in adj[i]:

            if visited[adjnode] == 0:
                x = self.dfs(adjnode, adj, visited, path)

                if x:
                    return True

            elif path[adjnode] == 1:
                return True

        path[i] = 0
        return False

    def isCyclic(self, adj: list[list[int]]) -> bool:

        visited = [0] * len(adj)
        path = [0] * len(adj)

        for i in range(len(adj)):
            if visited[i] == 0:
                ans = self.dfs(i, adj, visited, path)

                if ans:
                    return True

        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna