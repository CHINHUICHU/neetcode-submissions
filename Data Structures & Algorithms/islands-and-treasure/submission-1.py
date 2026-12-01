class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        m, n = len(grid), len(grid[0])
        dir = {(-1, 0), (1, 0), (0, -1), (0, 1)}

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j, 0))
        
        while q:
            i, j, d = q.popleft()
            for x, y in dir:
                next_i, next_j = i + x, j + y
                if 0 <= next_i < m and 0 <= next_j < n and grid[next_i][next_j] == (1 << 31) - 1:
                    grid[next_i][next_j] = d + 1
                    q.append((next_i, next_j, d + 1))
        