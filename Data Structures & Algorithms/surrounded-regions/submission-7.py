
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(row, col):
            stack = [(row, col)]
            regionList = []
            surroundedChecker = True

            while stack:
                row, col = stack.pop()

                if ((row, col) in visited or
                    board[row][col] != "O"):
                    continue

                visited.add((row, col))
                regionList.append((row, col))

                if (row == 0 or col == 0 or
                    row == rows - 1 or col == cols - 1):
                    surroundedChecker = False

                dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

                for dir_i, dir_j in dirs:
                    new_row = row + dir_i
                    new_col = col + dir_j

                    if (0 <= new_row < rows and
                        0 <= new_col < cols and
                        (new_row, new_col) not in visited and
                        board[new_row][new_col] == "O"):

                        stack.append((new_row, new_col))

            return surroundedChecker, regionList

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i, j) not in visited:
                    surroundedCheck, surroundedList = dfs(i, j)

                    if surroundedCheck:
                        for row, col in surroundedList:
                            board[row][col] = "X"
