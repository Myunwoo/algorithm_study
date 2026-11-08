class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        dc = [1, -1, 0, 0]
        dr = [0, 0, 1, -1]

        def dfs(curR, curC, color, graph):
            curColor = graph[curR][curC]
            graph[curR][curC] = color
            
            for i in range(4):
                newR = curR + dr[i]
                newC = curC + dc[i]
                if 0 <= newR < len(image) and 0 <= newC < len(image[0]) and graph[newR][newC] == curColor and graph[newR][newC] != color:
                    dfs(newR, newC, color, graph)
        
        dfs(sr, sc, color, image)

        return image