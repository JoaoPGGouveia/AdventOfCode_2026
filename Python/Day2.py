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
    currPos = 1
    return computeDist([dic[p] for p in program])

def partTwo(program):
    currPos = 1#dic[program[0]]
    l = [dic[p] for p in program]
    l.sort(reverse=True)
    ordered = [v for v in l if v == 1]
    ordered.extend([v for v in l if v > 1])
    return computeDist(ordered)



def main():
    with open("day2_input.txt",'r') as file:
        program = file.readline()
    print(partOne(program))
    print(partTwo(program))

main()
