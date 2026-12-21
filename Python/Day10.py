dic = {"#":0,".":1,"@":1,"S":2}

class Robot():
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def move(self,dx,dy):
        self.x = x+dx
        self.y = y+dy
    
    def getPos(self):
        return self.x, self.y

    def printPos(self):
        print(f'This robot is in the position [{self.x},{self.y}]')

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

    def movesToShelter(self):
        moves = []
        return moves

    def getRobots(self):
        return self.robots

    def printMap(self):
        for line in self.map:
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
                        region.addRobot(Robot(x,y))
                regionMap.append(mapLine)
                y+=1
        region.addMap(regionMap)
        regions.append(region)
    return regions

regs = readFile("day10_input.txt")

res = 1
for reg in regs:
    cost = 0
    for robot in reg.getRobots():
        x,y = robot.getPos()
        c = costToShelter(x,y,reg.getMap())
        cost+=c
    res*=cost 

print(f'The total cost is {res}')

#Para a segunda parte, possivelmente dá para fazer uma abordagem semelhante, ignorando as instruções em que nenhum deles se mexeu e aplicando o costToShelter a todos, ou algo parecido