import time

""" Part I """
# Starting with room T do 8 consecutive recursive expansions
# and then compute the least amount of steps to go from the left to the right
# The answer for the example is 19472200

# Hint: No matter how many times you expand, the entry/exits are always in the middle of the edges. This is due to input design

# Each room must have a representation of the costs -> n-s/n-e/n-w/s-e/s-w/s-n (positive int or -1 if unavailable)
# The cost of each room can be fully computed based only on the values of these costs for the different rooms at the previous level of recursion
# Only the first level must be computed using the mundane form

class Room:
    def __init__(self,name,recursive,mundane,costs):
        self.name = name
        self.recursive = recursive
        self.mundane = mundane
        self.costs = costs

    def getName(self):
        return self.name

    def getRecursive(self):
        return self.recursive

    def getMundane(self):
        return self.mundane

    def getCost(self):
        return self.costs

'''
The procedure
1 - Pick a starting node. Mark it as visited and put it in the waiting line.
2 - Take the node at the front of the line.
3 - Look at all its neighbors. For each neighbor that has not been visited yet, mark it visited and add it to the back of the line.
4 - Repeat steps 2 and 3 until the line is empty.'''

def printMatrix(matrix):

    for line in matrix:
        print(" ".join(str(line)))
    print()

def nullList(w,h):
    lst = []
    for _ in range(h):
        line = []
        for _ in range(w):
            line.append(None)
        lst.append(line)
    return lst

def computeDist(parents,o,e):
    x = e[0]
    y = e[1]
    dist = 0
    while x!=o[0] or y!=o[1]:
        if(parents[y][x]==None):
            return -1
        dist+=1
        parent = parents[y][x]
        x = parent[0]
        y = parent[1]
    return dist

def computeCosts(grid):
    costs= {'ns':-1,
    'ne':-1,
    'nw':-1,
    'se':-1,
    'sw':-1,
    'ew':-1}

    costMatrix = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]

    h = len(grid)
    w = len(grid)

    mW = w//2
    mH = h//2

    points = [[mW,0],[mW,h-1],[w-1,mH],[0,mH]] #N-S-E-W
    dirs = [[-1,0],[1,0],[0,-1],[0,1]]

    for o in range(len(points)):
        parents = nullList(w,h)
        toVisit = [points[o]]
        visited = []
        while len(toVisit)>0:
            currPoint = toVisit.pop(0)
            x = currPoint[0]
            y = currPoint[1]

            for d in dirs:
                x1 = x+d[0]
                y1 = y+d[1]
                if(x1>=0 and x1<w and y1>=0 and y1<h and grid[y1][x1]=='.' and [x1,y1] not in visited):
                    toVisit.append([x1,y1])
                    visited.append([x1,y1])
                    parents[y1][x1] = [x,y]
        for e in range(len(points)):
            if(e!=o):
                dist = computeDist(parents,points[o],points[e])
                costMatrix[o][e] = dist
    costs['ns'] = costMatrix[0][1]
    costs['ne'] = costMatrix[0][2]
    costs['nw'] = costMatrix[0][3]
    costs['se'] = costMatrix[1][2]
    costs['sw'] = costMatrix[1][3]
    costs['ew'] = costMatrix[2][3]

    return costs

def computeCostsRecursive(room,rooms):
    return -1


def getRooms(filename):
    rooms = {}
    mode = 0
    recursiveMap = []
    mundaneMap = []
    with open(filename, "r") as file:
        for line in file.readlines():
            if(line == '\n'):
                mode+=1
                if(mode == 4):
                    rooms[name]=Room(name,recursiveMap,mundaneMap,computeCosts(mundaneMap))
                    recursiveMap = []
                    mundaneMap = []
                    mode = 0
            elif(mode == 0):
                s = line.split("\"")
                name = s[1]
            elif(mode == 1):
                recursiveMap.append(line.strip('\n'))
            elif(mode == 2):
                mundaneMap.append(line.strip('\n'))
    rooms[name]=Room(name,recursiveMap,mundaneMap,computeCosts(mundaneMap))
    return rooms

rooms = getRooms("day12_input.txt")

""" for room in rooms.values():
    print(f'Room {room.getName()}')
    print()
    print("\n".join(room.getRecursive()))
    print()
    print("\n".join(room.getMundane()))
    print()
    print(room.getCost())
    print("-----------------") """