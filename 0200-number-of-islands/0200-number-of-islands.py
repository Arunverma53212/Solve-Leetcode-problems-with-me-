from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        visited = [[0 for _ in range(cols)] for _ in range(rows)]

        count = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == "1" and visited[r][c] == 0:

                    count += 1

                    que = deque()
                    que.append((r, c))
                    visited[r][c] = 1

                    while que:

                        i, j = que.popleft()

                        for x, y in [(-1, 0), (0, -1), (1, 0), (0, 1)]:

                            new_i = i + x
                            new_j = j + y

                            if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols:
                                continue

                            if grid[new_i][new_j] == "0":
                                continue

                            if visited[new_i][new_j] == 1:
                                continue

                            que.append((new_i, new_j))
                            visited[new_i][new_j] = 1

        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna