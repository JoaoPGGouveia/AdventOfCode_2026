import numpy as np
import time

def readFile(filename):
    forest = []
    forestFull = []
    with open(filename,"r") as file:
        for line in file.readlines():
            forest.append([i for i,c in enumerate(line.strip('\n')) if c=='#'])
            forestFull.append([1 if c=='#' else 0 for c in line.strip('\n')])
    return forest,forestFull

def partOne(forest):
    numSquares = 0
    for i in range(len(forest)-1):
        currLine = forest[i]
        for j in range(len(currLine)):
            pivot = currLine[j]
            for k in range(1,len(currLine)-j):
                dist = currLine[j+k]-pivot
                try:
                    if((pivot in forest[i+dist]) and (currLine[j+k] in forest[i+dist])):
                        numSquares+=1
                except:
                    continue
    return numSquares

def inBounds(pt,dim):
    return pt[0]>=0 and pt[0]<dim and pt[1]>=0 and pt[1]<dim

def partTwo(forest,forestFull):
    numSquares = 0
    dim = len(forestFull)
    forestNew = []
    for lineIdx,line in enumerate(forest):
        for v in line:
            forestNew.append([lineIdx,v])
    numPts = len(forestNew)
    for i in range(numPts-3):
        for j in range(i+1,numPts-2):
            pt1 = forestNew[i]
            pt2 = forestNew[j]
            v1 = [pt2[0]-pt1[0],pt2[1]-pt1[1]]
            for k in range(-1,2,2):
                v2 = [(-k)*v1[1],(k)*v1[0]]
                v3 = [v1[0]+v2[0],v1[1]+v2[1]]
                p3 = [pt1[0]+v2[0],pt1[1]+v2[1]]
                p4 = [pt1[0]+v3[0],pt1[1]+v3[1]]
                if(p3 in forestNew[j+1:] and p4 in forestNew[j+1:]): #This is not the fastest as searching takes time
                    numSquares+=1
                    break
    return numSquares

forest,forestFull = readFile("day3_input.txt")
p1 = partOne(forest)
p2 = partTwo(forest,forestFull)

print(f'The result of part One is {p1}')
print(f'The result of part Two is {p2}')