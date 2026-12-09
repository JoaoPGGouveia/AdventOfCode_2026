import numpy as np

""" 
1 | 2 | 4 | 6 
2 | 3 | 5 | 8
4 | 5 | 7 | 9
6 | 8 | 9 | ...
"""

def getDic(filename):
    dic = {}
    with open(filename,"r") as file:
        for line in file.readlines():
            s = line.strip('\n').split('-')
            key = int(s[0])
            if not key in dic.keys():
                dic[key]=[]
            for c in s[1].split(','):
                v =int(c)
                dic[key].append(v)
                if not v in dic.keys():
                    dic[v]=[]
                dic[v].append(key)
    return dic

def mode(lst):
    #print(f'mode of {lst}')
    return max(set(lst), key=lst.count)

def getGrid(filename):
    dic = getDic(filename)
    keys = list(dic.keys())
    values = list(dic.values())
    dim = int(np.sqrt(len(dic.values())))
    grid = -1*np.ones((dim,dim))
    #get the corners
    corners = [v for i,v in enumerate(keys) if len(values[i])==2]    
    grid[0,0] = corners[0]
    for d in range(1,2*dim):
        for n in range((d//2),-1,-1):
            i=d-n
            j=n
            if(i>=dim): break
            nbrs = []
            if i>0:
                nbrs = np.concatenate([nbrs,dic[grid[i-1,j]]]).tolist()
            if j>0:
                nbrs = np.concatenate([nbrs,dic[grid[i,j-1]]]).tolist()
            grid[i,j] = mode(nbrs)
            if i>0:
                dic[grid[i-1,j]].remove(grid[i,j])
                dic[grid[i,j]].remove(grid[i-1,j])
            if j>0:
                dic[grid[i,j-1]].remove(grid[i,j])
                dic[grid[i,j]].remove(grid[i,j-1])
            if(i==j): continue
            j=d-n
            i=n
            nbrs = []
            if i>0:
                nbrs = np.concatenate([nbrs,dic[grid[i-1,j]]]).tolist()
            if j>0:
                nbrs = np.concatenate([nbrs,dic[grid[i,j-1]]]).tolist()
            grid[i,j] = mode(nbrs)
            if i>0:
                dic[grid[i-1,j]].remove(grid[i,j])
                dic[grid[i,j]].remove(grid[i-1,j])
            if j>0:
                dic[grid[i,j-1]].remove(grid[i,j])
                dic[grid[i,j]].remove(grid[i,j-1])

    return dic,grid,dim

def partOne(filename):
    _,grid,dim = getGrid(filename)
    return grid[(dim-1)//2,(dim-1)//2]


def partTwo(filename,coord,cell):
    _,grid,_ = getGrid(filename)
    grid = np.array(grid)
    c1 = np.argwhere(grid == 1) # -> [47,30]
    c1= c1[0]
    c2 = np.argwhere(grid == 2) # -> [29,59]
    c2= c2[0]
    c3 = np.argwhere(grid == 3) # -> [56,35]
    c3= c3[0]

    x = [c1[0],c2[0],c3[0]]
    x_tilda = [coord[0][0],coord[1][0],coord[2][0]]
    y = [c1[1],c2[1],c3[1]]
    y_tilda = [coord[0][1],coord[1][1],coord[2][1]]

    u1 = np.array([x[1]-x[0],y[1]-y[0]]).transpose()
    u1_tilda = np.array([x_tilda[1]-x_tilda[0],y_tilda[1]-y_tilda[0]]).transpose()

    u2 = np.array([x[2]-x[0],y[2]-y[0]]).transpose()
    u2_tilda = np.array([x_tilda[2]-x_tilda[0],y_tilda[2]-y_tilda[0]]).transpose()

    u_tilda = np.dstack((u1_tilda,u2_tilda)).squeeze()
    u = np.dstack((u1,u2)).squeeze()

    rotM = np.matmul(u_tilda,np.linalg.inv(u))
    p1 = np.array(c1).transpose()
    p1_tilda = np.array(coord[0]).transpose()
    t = p1_tilda - np.matmul(rotM,p1)
    
    c = np.argwhere(grid == cell)
    c = np.array(c[0]).transpose()
    c_tilda = np.matmul(rotM,c) + t    

    return c_tilda


print(partOne('day6_input.txt'))
print(partTwo('day6_input_tst.txt',[[11,20],[10,22],[12,20]],7))
print(partTwo('day6_input.txt',[[47,30],[29,59],[56,35]],2026))
