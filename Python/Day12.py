import time
inverted = {'n':'s','s':'n','w':'e','e':'w'}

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

def printMatrix(matrix):
    print()
    for line in matrix:
        print(line)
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
    return dist+1 #This needs to count every place visited

def getCost(costMatrix):
    coords = ['n','s','e','w']
    costs={}
    for i in range(len(coords)):
        for j in range(len(coords)):
            if(i!=j):
                costs[coords[i]+coords[j]] = costMatrix[i][j]

    return costs

def computeCosts(grid):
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

    return getCost(costMatrix)

def computeDistWeighted(parents,o,e,costs,grid,entrySide,exitSide):
    
    cost = 0
    p = e
    entryS = entrySide
    j=0
    while(p[1]!=o[1]):
        #Cost of traveling through the rooms
        coords = p[1]
        x = coords[0]
        y = coords[1]
        roomType = grid[y][x]
        if(parents[y][x]==None):
            return -1
        parent = parents[y][x]

        exitS = parent[0]
        coords = parent[1]
        cost += costs[roomType][entryS+exitS]
        j+=1
        p = (exitS,coords)
        entryS = inverted[exitS]
    
    #Cost of traveling through the last room
    coords = o[1]
    x = coords[0]
    y = coords[1]
    roomType = grid[y][x]
    cost += costs[roomType][entryS+exitSide]
    return cost

#This is a variant of the BFS algorithm where it also stores the direction of the "door" where we entered the room. That can be used for the path reconstruction
def computeCostsRecursive(costs,maps):
    costs_new = {}
    for room in maps.keys():
        
        costMatrix = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
        grid = maps[room]

        h = len(grid)
        w = len(grid)
        mW = w//2
        mH = h//2

        points = [('n',[mW,0]),('s',[mW,h-1]),('e',[w-1,mH]),('w',[0,mH])] #N-S-E-W

        dirs = [('w',[-1,0]),('e',[1,0]),('n',[0,-1]),('s',[0,1])]

        for o in range(len(points)):
            parents = nullList(w,h)
            toVisit = [points[o]] #(entrySide,coordinates)
            visited = [points[o][1]] #(coordinates)
            while len(toVisit)>0:
                currPoint = toVisit.pop(0)
                entryPoint = currPoint[0]
                coord = currPoint[1]
                x = coord[0]
                y = coord[1]
                roomType = grid[y][x]
                roomCosts = costs[roomType]
                for d in dirs:
                    exitPoint = d[0]
                    if(exitPoint == entryPoint):
                        continue
                    if(roomCosts[entryPoint+exitPoint]==-1):
                        continue
                    dc = d[1]
                    x1 = x+dc[0]
                    y1 = y+dc[1]
                    if(x1>=0 and x1<w and y1>=0 and y1<h and [x1,y1] not in visited):
                        toVisit.append((inverted[exitPoint],[x1,y1]))
                        visited.append([x1,y1])
                        parents[y1][x1] = (inverted[exitPoint],[x,y])# (where it came from, coordinates)
            for e in range(len(points)):
                if(e!=o):
                    lastPoint = points[e]
                    coords = lastPoint[1]
                    x = coords[0]
                    y = coords[1]
                    exitPoint = lastPoint[0]
                    dist = computeDistWeighted(parents,points[o],points[e],costs,grid,points[e][0],points[o][0])
                    costMatrix[o][e] = dist

        costs_new[room] = getCost(costMatrix)

    return costs_new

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

t1 = time.time()
rooms = getRooms("day12_input.txt")
print(time.time()-t1)
recursive = {}
costs   = {}
for key in rooms.keys():
    recursive[key]=rooms[key].getRecursive()
    costs[key]=rooms[key].getCost()

for i in range(8):
    t1 = time.time()
    costs = computeCostsRecursive(costs,recursive) 
    print(f'Iteration {i} - {costs['T']['ew']-1} - {time.time()-t1}') #The -1 here discounts the starting point

#This implementation is such that every iteration takes approximatelly the same amount of time. That time depends only on the size of the room