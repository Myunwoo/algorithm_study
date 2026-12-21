from collections import deque

def solution(rectangle, characterX, characterY, itemX, itemY):
    answer = 0
    maxLen = 102
    
    graph = [[0 for _ in range(maxLen)] for _ in range(maxLen)]
    for a, b, c, d in rectangle:
        for i in range(a*2, c*2+1):
            for j in range(b*2, d*2+1):
                graph[i][j] = 1
    
    m = []
    dx = [1, -1, 0, 0, 1, 1, -1, -1]
    dy = [0, 0, 1, -1, 1, -1, 1, -1]
    for i in range(maxLen):
        for j in range(maxLen):
            if graph[i][j] == 0:
                continue
            inner = True
            for k in range(8):
                nx = i + dx[k]
                ny = j + dy[k]
                if nx < 0 or nx >= maxLen or ny < 0 or ny >= maxLen or graph[nx][ny] == 0:
                    inner = False
                    break
            if inner:
                m.append([i, j])
    
    for ix, iy in m:
        graph[ix][iy] = 0
        
    characterX *= 2
    characterY *= 2
    itemX *= 2
    itemY *= 2
    
    dq = deque()
    dq.append([characterX, characterY])
    graph[characterX][characterY] = 2
    while dq:
        curX, curY = dq.popleft()
        if curX == itemX and curY == itemY:
            return (graph[curX][curY] - 2) // 2
        dx = [1, -1, 0, 0]
        dy = [0, 0, 1, -1]
        
        for i in range(4):
            nx = curX + dx[i]
            ny = curY + dy[i]
            if 0 <= nx < maxLen and 0 <= ny < maxLen and graph[nx][ny] == 1:
                graph[nx][ny] = graph[curX][curY] + 1
                dq.append([nx, ny])
    
    return -1