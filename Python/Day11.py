
''' Part 1 '''
def processFile(filename, acc):
    with open(filename,"r") as file:
        for line in file.readlines():
            words = line.strip('\n').split(' = ')
            operation = words[1]
            if("if" in operation):
                s = operation.split(' if ')
                if(eval(s[1])):
                    acc = eval(s[0])
            else:
                acc = eval(operation)
    return acc

''' Part 2 '''
import numpy as np

def applyCond(cond,targets,reverse = False):
    goals = []
    s = cond.split(" ")
    v = int(s[2])
    for pair in targets:
        mi = min(pair)
        mx = max(pair)
        if(s[1]=='>'):
            if(reverse): #<=
                if(mi<=v):
                    goals.append((mi,min([mx,v])))
            else: #>
                if(mx>v):
                    goals.append((max([mi,v+1]),mx))
        else:
            if(reverse): #>=
                if(mx>=v):
                    goals.append((max([mi,v]),mx))
            else: #<
                if(mi<v):
                    goals.append((mi,min([mx,v-1])))
    return goals    

def reverseOp(operation,targets):
    s = operation.split(" ")
    goals = []
    s = operation.split(" ")
    for pair in targets:
        mi = min(pair)
        mx = max(pair)
        if(s[1]=='+'):
            goals.append((mi-int(s[2]),mx-int(s[2])))
        else:
            goals.append((int(s[0])-mx,int(s[0])-mi))
    return goals

def mergePair(p1,p2):
    mi1 = min(p1)
    mi2 = min(p2)
    mx1 = max(p1)
    mx2 = max(p2)

    if(mx1<mi2-1 or mx2<mi1-1): #Disjoint pairs
        return -1
    mx = max((mx1,mx2))
    mi = min((mi1,mi2))
    return (mi,mx)

def merge(targets):
    targets.sort()
    goals = []
    idx = 1
    currPair = targets[0]
    while idx<len(targets):
        newPair = mergePair(currPair,targets[idx])
        if(newPair == -1):
            goals.append(currPair)
            currPair = targets[idx]
        else:
            currPair = newPair
        idx+=1
    
    goals.append(currPair)
    return goals

def computeNumValues(ranges):
    num = 0
    for pair in ranges:
        num += pair[1]-pair[0]+1
    return num

def processFileReverse(filename,target):
    lines = []
    with open(filename,"r") as file:
        for line in file.readlines():
            lines.append(line.strip('\n'))
    
    origins = [(target,target)]

    idx = len(lines)-1
    while(idx>=0):
        instruction = lines[idx]
        operation = instruction.split(" = ")
        operation = operation[1]
        if(" if " in operation):
            s = operation.split(" if ")

            cond = s[1]
            rem = applyCond(cond,origins,True)

            op = s[0]
            proc = reverseOp(op,origins)
            proc = applyCond(cond,proc)

            origins = rem+proc
        else:
            origins = reverseOp(operation,origins)
        origins = merge(origins)
        idx-=1
    return origins

p1 = processFile('day11_input.txt',2026);
origins = processFileReverse("day11_input.txt",2026)
p2 = computeNumValues(origins)
print(f'The result of part One is {p1}')
print(f'The result of part Two is {p2}')

