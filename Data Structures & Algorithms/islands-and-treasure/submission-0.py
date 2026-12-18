from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        treasure = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    treasure.append((i, j))

        q = deque(treasure)
        dirs = [(0,1), (0, -1), (1, 0), (-1, 0)]

        while q:
            row, col = q.popleft()

            for dir_i, dir_j in dirs:
                new_row = row + dir_i
                new_col = col + dir_j

                if (0 <= new_row < len(grid)) and (0 <= new_col < len(grid[0])) and grid[new_row][new_col] == 2147483647:
                    grid[new_row][new_col] = grid[row][col] + 1
                    q.append((new_row, new_col))