import numpy as np
from queue import PriorityQueue
from itertools import count

#countmisplacedtiles
def h(state, goal):
    return np.sum((state!=goal)&(state!=0))
#possiblenextstates
def moves(state):
    r,c = np.argwhere(state==0)[0]
    result = []

    for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
        nr, nc = r+dr, c+dc

        if 0<=nr<3 and 0<=nc<3:
            new = state.copy()
            new[r,c], new[nr, nc] = new[nr, nc], new[r,c]
            result.append(new)
    return result
def astar(start, goal):
    q = PriorityQueue()
    tie = count()

    q.put((h(start, goal), next(tie), start, [start]))
    best = {str(start):0}

    while not q.empty():
        _,_,cur, path = q.get()
        g = len(path)-1

        if np.array_equal(cur, goal):
            return path

        for nxt in moves(cur):
            new_g = g+1
            key = str(nxt)

            if new_g < best.get(key, float('inf')):
                best[key] = new_g
                f = new_g + h(nxt, goal)
                q.put((f, next(tie), nxt, path+[nxt]))
    return None
#main
start = np.array([[2,8,3], [1,6,4], [7,0,5]])
goal = np.array([[1,2,3], [8,0,4], [7,6,5]])

path = astar(start, goal)
if path:
    for state in path:
        print(state, "\n")
    print("no of moves: ", len(path)-1)
else:
    print("no soln")