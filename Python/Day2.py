dic = {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6}

def computeDist(seq):
    currPos=1
    dist = 0
    for p in seq:
        nextPos = p
        if(nextPos>currPos):
            dist+=(nextPos-currPos)
        else:
            dist+=6+(nextPos-currPos)
        currPos = nextPos
    return dist

def partOne(program):
    return computeDist([dic[p] for p in program])

def partTwo(program):
    l = [dic[p] for p in program]
    l.sort(reverse=True)
    ordered = [v for v in l if v == 1]
    ordered.extend([v for v in l if v > 1])
    return computeDist(ordered)




with open("day2_input.txt",'r') as file:
    program = file.readline()

p1 = partOne(program)
p2 = partTwo(program)

print(f'The result of part One is {p1}')
print(f'The result of part Two is {p2}')
