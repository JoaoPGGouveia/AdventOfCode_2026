# For Part I this is enough
def generateInstructions(filename):
    dic = {}
    with open(filename,"r") as file:
        for line in file.readlines():
            s = line.strip('\n').split(' is ')
            key = s[0]
            if(not key in dic.keys()): dic[key] = []
            values = s[1]
            if 'at ' in values:
                v = values.strip('at ').split(',')
                dic[key].append([int(v[0]),int(v[1])])
            elif 'from' in values:
                instr = values.split(" from ")
                d = instr[1]
                v = instr[0].split(',')
                if(not d in dic.keys()): dic[d] = []
                dic[d].append([-int(v[0]),-int(v[1]),key])
                dic[key].append([int(v[0]),int(v[1]),d])
            elif 'between' in values:
                v = values.strip('between ').split(' and ')
                dic[key].append(v)
    return dic

def processInstruction(dic,key,o=''):
    instrs = dic[key]
    for instr in instrs:
        if len(instr)==2:
            if isinstance(instr[0], int):
                return dic, instr
            else:
                dic, a = processInstruction(dic,instr[0],key)
                dic, b = processInstruction(dic,instr[1],key)
                r = [0.5*(a[0]+b[0]),0.5*(a[1]+b[1])]
                dic[key] = r
                return dic, r
        else:
            if(instr[2]==o):continue
            dic, a = processInstruction(dic,instr[2],key)
            r = [a[0]+instr[0],a[1]+instr[1]]
            dic[key] = r
            return dic, r

d = generateInstructions('day7_input.txt')
d,r = processInstruction(d,'SHOVEL')
print(r)

# Part II gets harder and an algebraic solver is needed
from z3 import Real, Solver, sat
def getModel(filename):
    variables = {}
    s = Solver()

    with open(filename,"r") as file:
        for line in file.readlines():
            sentence = line.strip('\n').split(' is ')
            value1 = sentence[0]
            instr = sentence[1]
            ax = Real(value1+'x')
            ay = Real(value1+'y')
            variables[value1] = (ax,ay)
            if 'at ' in instr:
                v = instr.strip('at ').split(',')
                vx = int(v[0])
                vy = int(v[1])
                s.add(ax == vx,ay == vy)

            elif 'from' in instr:
                v = instr.split(" from ")
                value2 = v[1]
                bx = Real(value2+'x')
                by = Real(value2+'y')
                variables[value2] = (bx,by)

                coords = v[0].split(',')
                s.add(ax == bx+int(coords[0]),ay == by+int(coords[1]))

            elif 'between' in instr:
                v = instr.strip('between ').split(' and ')
                value2 = v[0]
                bx = Real(value2+'x')
                by = Real(value2+'y')
                variables[value2] = (bx,by)
                value3 = v[1]
                cx = Real(value3+'x')
                cy = Real(value3+'y')
                variables[value3] = (cx,cy)
                s.add(ax == 0.5*(bx+cx),ay == 0.5*(by+cy))
    if(s.check()==sat):
        return s.model(),variables
    else:
        print("Impossible to Solve")
        return -1

model,variables = getModel('day7_input.txt')
print(len(variables.keys()))
x = variables['X']
shovel = variables['SHOVEL']
print(f'[{model.evaluate(shovel[0])},{model.evaluate(shovel[1])}]')
print(f'[{model.evaluate(x[0])},{model.evaluate(x[1])}]')

n=0
for var in variables.keys():
    v = variables[var]
    x = model.evaluate(v[0])
    y = model.evaluate(v[1])
    if(x==0 and y==0):
        n+=1
        print(f'{var} - [{x},{y}] - {n}')
