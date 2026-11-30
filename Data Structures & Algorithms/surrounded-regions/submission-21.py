class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        sources = []

        for r in range(m):
            if board[r][0] == 'O':
                sources.append((r, 0))
            if board[r][n - 1] == 'O':
                sources.append((r, n - 1))
        for c in range(n):
            if board[0][c] == 'O':
                sources.append((0, c))
            if board[m - 1][c] == 'O':
                sources.append((m - 1, c))

        def dfs(r, c):
            if min(r, c) < 0 or r >= m or c >= n or board[r][c] != 'O':
                return
            board[r][c] = 'C'
            for dr, dc in directions:
                dfs(r + dr, c + dc)
        
        for r, c in sources:
            dfs(r, c)
            
        for r in range(m):
            for c in range(n):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'C':
                    board[r][c] = 'O'
        