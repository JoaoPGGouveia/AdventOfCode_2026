import time
import heapq
import copy

dic = {"#":0,".":1,"@":3,"S":2}

''' Part I '''

class Robot():
    def __init__(self,x,y,grid):
        self.x = x
        self.y = y
        self.grid = grid
    
    def move(self,dx,dy):
        xx = self.x+dx
        yy = self.y+dy
        if(isValid(xx,yy,self.grid)):
            self.x = xx
            self.y = yy

    def setPos(self,pos):
        self.x = pos[0]
        self.y = pos[1]

    def getPos(self):
        return self.x, self.y

    def printPos(self):
        print(f'This robot is in the position [{self.x},{self.y}]')

def isValid(x,y,grid):
    w = len(grid[0])
    h = len(grid)
    return x>=0 and x<w and y>=0 and y<h and grid[y][x]!=0

class Region():
    def __init__(self):
        self.map = []
        self.robots = []
    
    def addRobot(self,robot):
        self.robots.append(robot)
    
    def addMap(self,m):
        self.map = m

    def getMap(self):
        return self.map

    def getRobots(self):
        return self.robots

def printMap(map):
    for line in map:
        print(*line, sep="")

def costToShelter(x,y,m):
    if(m[y][x]==dic['#']):
        return -1
    if(m[y][x]==dic['S']):
        return 0

    m[y][x]=dic['#']
    costs = [costToShelter(x-1,y,m),costToShelter(x+1,y,m),costToShelter(x,y-1,m),costToShelter(x,y+1,m)]
    costs = [c for c in costs if c!=-1]
    if(len(costs)==0):
        return -1
    else:
        return 1+min(costs)

def readFile(filename):
    regions=[]

    with open(filename,"r") as file:
        region = Region()
        y = 0
        regionMap = [] 
        for line in file.readlines():
            if line =='\n':
                region.addMap(regionMap)
                regions.append(region)
                region = Region()
                regionMap = []
                y=0
            else:
                mapLine = []
                for x,char in enumerate(line.strip('\n')):
                    mapLine.append(dic[char])
                    if(char=='@'):
                        region.addRobot(Robot(x,y,regionMap))
                regionMap.append(mapLine)
                y+=1
        region.addMap(regionMap)
        regions.append(region)
    return regions

def partOne(filename):
    regs = readFile("day10_tst.txt")
    res = 1
    for reg in regs:
        cost = 0
        for robot in reg.getRobots():
            x,y = robot.getPos()
            c = costToShelter(x,y,reg.getMap())
            cost+=c
        res*=cost
    return res 

''' Part II '''


def heuristic(positions,regMap):
    cost = []
    for position in positions:
        x = position[0]
        y = position[1]
        m = copy.deepcopy(regMap)
        c = costToShelter(x,y,m)
        cost.append(c)
    return max(cost)

def astar(region):
    grid = region.getMap()
    robots = region.getRobots()
    numRows = len(grid)
    numCols = len(grid[0])
    start = []
    for robot in robots:
        start.append(tuple(robot.getPos()))
    start  = tuple(start)
    
    g = {start: 0}                              # best known cost from start
    parent = {start: None}                      # for rebuilding the path
    closed = set()                              # nodes already expanded
    open_heap = [(heuristic(start,grid), 0, start)]          # entries: (f, -g for tie-break, node)

    while open_heap:
        f, numSteps, currentState = heapq.heappop(open_heap)
        """ print(len(open_heap), end = " - ")
        print(currentState , end=" - ")
        print(f-numSteps , end=" - ") """

        if currentState in closed:
            #print("ignoring")                       # stale duplicate entry, skip it
            continue

        if (f-numSteps)==0:                         # goal is accepted when REMOVED from the queue
            path = []
            while currentState is not None:
                path.append(currentState)
                currentState = parent[currentState]
            #print("Done")
            return path

        closed.add(currentState)
        #print("Analysing")
        for direction in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
            #print(currentState , end=" --> ")
            for i in range(len(robots)):
                robots[i].setPos(currentState[i])

            nextState = []
            for robot in robots:
                robot.move(direction[0],direction[1])
                nextState.append(tuple(robot.getPos()))
            nextState = tuple(nextState)
            #print(nextState)

            if nextState in closed:
                #print(f'Ignoring {nextState} - {direction}')
                continue
            new_g = g[currentState] + 1
            if new_g < g.get(nextState, float('inf')):    # better route found
                g[nextState] = new_g
                parent[nextState] = currentState
                h = heuristic(nextState,grid)
                heapq.heappush(open_heap, (new_g + h, new_g, nextState))
                #print(f'{currentState} -> {nextState} | {direction} | g: {new_g} | h: {h}')
    return None 

def computeStateChange(ps,cs):
    trans = {(1,0):'R',(-1,0):'L',(0,1):'D',(0,-1):'U'}
    for i in range(len(ps)):
        css = cs[i]
        pss = ps[i]
        if(css == pss):
            continue
        else:
            return trans[(css[0]-pss[0],css[1]-pss[1])]

def partTwo(filename):
    regs = readFile("day10_tst.txt")
    res=1
    for reg in regs:
        #printMap(reg.getMap())
        path = astar(reg)
        cost = len(path)-1
        print(f'The intermediate cost is {cost}')
        ps = path[-1]
        for i in range(2,len(path)):
            cs = path[-i]
            print(computeStateChange(ps,cs),end="")
            ps = cs
        print()
        res*=cost
    return res

t1 = time.time()
r1 = partOne("day10_input.txt")
t2 = time.time()
r2 = partTwo("day10_input.txt")
t3 = time.time()

print(f'The final result for part One is {r1} and it ran in {t2-t1}s')
print(f'The final result for part Two is {r2} and it ran in {t3-t2}s')