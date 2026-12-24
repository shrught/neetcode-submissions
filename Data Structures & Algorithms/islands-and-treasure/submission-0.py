class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # instead of traversing from each starting point to the chest, we can start from the chest and conduct BFS. 
        # find the treasures pos
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2147483647
        q = deque()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for c in range(COLS):
            for r in range(ROWS):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # Check boundaries and unvisited land
                if (
                    nr < 0 or nr >= ROWS or
                    nc < 0 or nc >= COLS or
                    grid[nr][nc] != INF
                ):
                    continue

                # update shortest path
                grid[nr][nc] = grid[r][c] + 1

                q.append((nr, nc))



        