class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        pac = set()
        atl = set()
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]

        def dfs(r, c, prev, ocean):
            if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in ocean or prev > heights[r][c]:
                    return

            ocean.add((r, c))
            for dr, dc in directions:
                dfs(dr + r, dc + c, heights[r][c], ocean)

        for r in range(ROWS):
            dfs(r, 0, 0, pac)
            dfs(r, COLS - 1, 0, atl)

        for c in range(COLS):
            dfs(0, c, 0, pac)
            dfs(ROWS - 1, c, 0, atl)

        res = atl.intersection(pac)
        return list(res)

        