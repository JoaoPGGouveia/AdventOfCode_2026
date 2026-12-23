import numpy as np

def processFile(filename):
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
    return v

def partOne(filename):
    v = processFile(filename)
    return v[-1]*v[-2]*v[-3]

def partTwo(filename):
    v = processFile(filename)    
    return v[0]*v[1]*v[2]

p1 = partOne("day1_input.txt")
p2 = partTwo("day1_input.txt")

print(f'The result of part One is {p1}')
print(f'The result of part Two is {p2}')