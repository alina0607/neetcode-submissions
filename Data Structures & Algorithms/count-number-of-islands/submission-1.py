class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        directions = [[0,1],[0,-1],[1,0],[-1,0]]

        def dfs(r,c):
            if r<0 or c<0 or r>=ROWS or c>=COLS: return

            if (r,c) in seen: return
            #water case
            if grid[r][c] == "0": return
            
            seen.add((r,c))
            for dr, dc in directions:
                dfs(r+dr,c+dc)
            
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] != "0" and (r,c) not in seen:
                    dfs(r,c)
                    res+=1
        
        return res

