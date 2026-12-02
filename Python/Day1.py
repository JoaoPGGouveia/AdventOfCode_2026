import numpy as np

def partOne(filename):
    l = []
    with open(filename,"r") as file:
        for line in file.readlines():
            l.append(int(line.strip('\n')))
    m = np.max(l)
    
    results = np.zeros(m+1)
    
    for v in l:
        results[v]=results[v]+1

    permutation = sorted(range(len(results)), key=results.__getitem__)
    v = [p for p in permutation if results[p]!=0]

    return v[-1]*v[-2]*v[-3]

def partTwo(filename):
    l = []
    with open(filename,"r") as file:
        for line in file.readlines():
            l.append(int(line.strip('\n')))
    m = np.max(l)
    results = np.zeros(m+1)
    for v in l:
        results[v]=results[v]+1
    
    permutation = sorted(range(len(results)), key=results.__getitem__)
    v = [p for p in permutation if results[p]!=0]
    
    return v[0]*v[1]*v[2]

print(partOne("day1_list.txt"))
print(partTwo("day1_list.txt"))