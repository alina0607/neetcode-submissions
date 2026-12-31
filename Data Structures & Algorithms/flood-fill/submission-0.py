class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        seen = set()
        ROWS,COLS = len(image), len(image[0])
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        oldColor = image[sr][sc]

        def dfs(r,c):

            if r<0 or c<0 or r>=ROWS or c>= COLS:
                return
            
            if (r,c) in seen: return
            if image[r][c] != oldColor: return

            image[r][c] = color
            seen.add((r,c))
            for dr,dc in directions:
                dfs(r+ dr,c+ dc)

        dfs(sr,sc)
        return image