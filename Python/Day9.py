''' Part I '''

from enum import IntEnum

costs = {
'.':0,
'#':0,
'|': 2,
'-': 3,
'F': 5,
'7': 7,
'L': 11,
'J': 13
}

class Sides(IntEnum):
    TOP_VERT = 1
    TOP_HORIZ = 2
    BOT_VERT = 3
    BOT_HORIZ = 4
    RIGHT_VERT = 5
    RIGHT_HORIZ = 6
    LEFT_VERT = 7
    LEFT_HORIZ = 8

def printGrid(grid):
    for line in grid:
        for char in line:
            print(char,end='')
        print() 

def computeCost(grid):
    totalCost = 0
    for y in range(len(grid)):
        line = grid[y]
        for x in range(len(line)):
            totalCost+=(1+y+1000*x)*costs[line[x]]
    return totalCost

def getGrid(filename):
    grid = []
    with open(filename,'r') as file:
        for line in file.readlines():
            grid.append([c for c in line.strip('\n')])
    return grid

def isValidSide(x,y,grid,h,w,side):
    match side:
        case Sides.TOP_VERT:
            return (y!=0 and (grid[y-1][x] not in ['J','-','L','#']))
        case Sides.TOP_HORIZ:
            return (y == 0 or (y!=0 and (grid[y-1][x] not in ['F','|','7'])))
        case Sides.BOT_VERT:
            return (y!=h-1 and (grid[y+1][x] not in ['7','-','F','#']))
        case Sides.BOT_HORIZ:
            return (y == h-1 or (y!=h-1 and (grid[y+1][x] not in ['L','|','J'])))
        case Sides.RIGHT_VERT:
            return (x == w-1 or (x!=w-1 and (grid[y][x+1] not in ['J','-','7'])))
        case Sides.RIGHT_HORIZ:
            return (x != w-1 and (grid[y][x+1] not in ['L','|','F','#']))
        case Sides.LEFT_VERT:
            return (x == 0 or (x!=0 and (grid[y][x-1] not in ['F','-','L']))) 
        case Sides.LEFT_HORIZ:
            return (x != 0 and (grid[y][x-1] not in ['J','|','7','#']))
        case _:
            return False

def isValid(trace,x,y,grid,h,w):
    match trace:
        case '|':
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_VERT)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_VERT)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_VERT)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_VERT)
        case '-':
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_HORIZ)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_HORIZ)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_HORIZ)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_HORIZ)
        case 'F':
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_HORIZ)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_VERT)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_VERT)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_HORIZ)
        case '7':
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_HORIZ)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_VERT)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_HORIZ)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_VERT)
        case 'L':
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_VERT)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_HORIZ)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_VERT)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_HORIZ)
        case 'J':            
            c1 = isValidSide(x,y,grid,h,w,Sides.TOP_VERT)
            c2 = isValidSide(x,y,grid,h,w,Sides.BOT_HORIZ)
            c3 = isValidSide(x,y,grid,h,w,Sides.LEFT_HORIZ)
            c4 = isValidSide(x,y,grid,h,w,Sides.RIGHT_VERT)
        case _:
            return False
    return c1 and c2 and c3 and c4

def completeGrid(grid):
    h = len(grid)
    w = len(grid[0])
    processor = []
    for line in grid:
        processorLine= []
        for trace in line:
            if(trace == '.'):
                processorLine.append(['|','-','F','7','J','L'])
            else:
                processorLine.append([trace])
        processor.append(processorLine)
    while True:
        changesMade = 0
        for y in range(len(processor)):
            line = processor[y]
            for x in range(len(line)):
                trace = line[x]               
                if(len(trace)!=1):
                    line[x] = [t for t in trace if isValid(t,x,y,grid,h,w)]
                    if(len(trace)!=len(line[x])):
                        changesMade+=1
                    if(len(line[x])==1):
                        grid[y][x]=line[x][0]
            processor[y] = line
        if(changesMade==0):
            break
    return grid, processor


grid = getGrid('day9_input.txt')
gridComplete,processor = completeGrid(grid)
print(computeCost(gridComplete))

'''Part II'''

from ortools.sat.python import cp_model

#Needed to give an ID to each place on the grid
def node(r, c, numCols):
    return r * numCols + c

def getModel(processor):
    #Processor gives each possible simbol for a certain place on the grid
    model = cp_model.CpModel()
    symb = {}
    arcs=[]

    symbols = list(costs.keys())
    #symbols.remove('.')
    numCols = len(grid[0])
    numRows = len(grid)

    #Create the variables and create skip cells
    for c in range(numCols):
        for r in range(numRows):
            for s in symbols:
                symb[r,c,s] = model.new_bool_var(f'{r}_{c}_{s}')
            skip = model.new_bool_var(f'skip_{r}_{c}')
            model.add(skip == sum(symb[r,c,s] for s in ["#"]))
            arcs.append((node(r, c,numCols), node(r, c,numCols), skip))

    #Create the constrains and the loop
    for r in range(numRows):
        for c in range(numCols):
            # Symbol Layer
            for s in symbols:                
                if(s not in processor[r][c]):
                    model.add_bool_and(symb[r,c,s].Not())
                elif(len(processor[r][c])==1):
                    model.add_bool_and(symb[r,c,s])
                else:
                    #top
                    if(r>0):
                        rr = r-1
                        cc = c
                        if(s in ['|','L','J']):
                            model.add_bool_or([symb[rr,cc,'|'], symb[rr,cc,'7'], symb[rr,cc,'F']]).only_enforce_if(symb[r, c, s])                  
                        else:
                            model.add_bool_or([symb[rr,cc,'-'], symb[rr,cc,'L'], symb[rr,cc,'J'], symb[rr,cc,'#']]).only_enforce_if(symb[r, c, s])                  
                    #bot
                    if(r<numRows-1):
                        rr = r+1
                        cc = c
                        if(s in ['-','L','J']):
                            model.add_bool_or([symb[rr,cc,'-'], symb[rr,cc,'7'], symb[rr,cc,'F'], symb[rr,cc,'#']]) .only_enforce_if(symb[r, c, s])                                   
                        else:
                            model.add_bool_or([symb[rr,cc,'|'], symb[rr,cc,'L'], symb[rr,cc,'J']]).only_enforce_if(symb[r, c, s])
                    #left
                    if(c>0):
                        rr = r
                        cc = c-1
                        if(s in ['|','L','F']):
                            model.add_bool_or([symb[rr,cc,'|'], symb[rr,cc,'7'], symb[rr,cc,'J'], symb[rr,cc,'#']]).only_enforce_if(symb[r, c, s])
                        else:
                            model.add_bool_or([symb[rr,cc,'-'], symb[rr,cc,'L'], symb[rr,cc,'F']]).only_enforce_if(symb[r, c, s])
                    #right
                    if(c<numCols-1):
                        rr = r
                        cc = c+1
                        if(s in ['-','L','F']):
                            model.add_bool_or([symb[rr,cc,'-'], symb[rr,cc,'7'], symb[rr,cc,'J']]).only_enforce_if(symb[r, c, s])
                        else:
                            model.add_bool_or([symb[rr,cc,'|'], symb[rr,cc,'L'], symb[rr,cc,'F'], symb[rr,cc,'#']]).only_enforce_if(symb[r, c, s])

            model.add_exactly_one(symb[r, c, s] for s in symbols)

            # Arcs Layer
            for rr, cc, mine, theirs in ((r, c + 1, ['-','L','F'], ['-','J','7']),    # edge to the right
                                         (r + 1, c, ['|','F','7'], ['|','J','L'])):     # edge below
                if rr >= numRows or cc >= numCols:
                    continue
                # c1: does cell (r,c) open toward the neighbor?
                c1 = sum(symb[r, c, t] for t in mine if t in symbols)
                # c2: does the NEIGHBOR open back toward (r,c)?
                c2 = sum(symb[rr, cc, t] for t in theirs if t in symbols)

                fwd  = model.new_bool_var(f'arc_{r}_{c}_to_{rr}_{cc}')
                back = model.new_bool_var(f'arc_{rr}_{cc}_to_{r}_{c}')
                model.add(fwd + back == c1)
                model.add(fwd + back == c2)
                arcs.append((node(r, c, numCols),   node(rr, cc, numCols), fwd))
                arcs.append((node(rr, cc, numCols), node(r, c, numCols),   back))

    model.add_circuit(arcs)

    return model,symb

solver = cp_model.CpSolver()
model,symb = getModel(processor)
status = solver.Solve(model)
for key in symb.keys():
    if(solver.value(symb[key])==1):
        r = key[0]
        c = key[1]
        s = key[2]
        grid[r][c] = s

printGrid(grid)
print(computeCost(grid))
print(solver.StatusName(status))