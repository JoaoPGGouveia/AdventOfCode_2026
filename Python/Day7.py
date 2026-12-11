""" def generateInstructions(filename):
    dic = {}
    with open(filename,"r") as file:
        for line in file.readlines():
            s = line.strip('\n').split(' is ')
            key = s[0]
            values = s[1]
            if 'at ' in values:
                v = values.strip('at ').split(',')
                dic[key] = [int(v[0]),int(v[1])]
            elif 'from' in values:
                instr = values.split(" from ")
                d = instr[1]
                v = instr[0].split(',')
                dic[key] = [int(v[0]),int(v[1]),d]
            elif 'between' in values:
                v = values.strip('between ').split(' and ')
                dic[key] = v
    return dic

def processInstruction(dic,key):
    instr = dic[key]
    if len(instr)==2:
        if isinstance(instr[0], int):
            return dic, instr
        else:
            dic, a = processInstruction(dic,instr[0])
            dic, b = processInstruction(dic,instr[1])
            r = [0.5*(a[0]+b[0]),0.5*(a[1]+b[1])]
            dic[key] = r
            return dic, r
    else:
        dic, a = processInstruction(dic,instr[2])
        r = [a[0]+instr[0],a[1]+instr[1]]
        dic[key] = r
        return dic, r """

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
        print(f'To Process - {key} | {o} | {instr}')
        if len(instr)==2:
            if isinstance(instr[0], int):
                print(f'Processing')
                return dic, instr
            else:
                print(f'Processing')
                dic, a = processInstruction(dic,instr[0],key)
                dic, b = processInstruction(dic,instr[1],key)
                r = [0.5*(a[0]+b[0]),0.5*(a[1]+b[1])]
                dic[key] = r
                return dic, r
        else:
            if(instr[2]==o):continue
            print(f'Processing')
            dic, a = processInstruction(dic,instr[2],key)
            r = [a[0]+instr[0],a[1]+instr[1]]
            dic[key] = r
            return dic, r

d = generateInstructions('day7_input.txt')
print(d['DMQ'])
""" d,r = processInstruction(d,'SHOVEL')
print(r) """
d,r = processInstruction(d,'X')
print(r)

#Para fazer a parte 2 tenho de ter em consideração que alguns pontos apenas são referênciados como [A está a dx,dy de B] e [C está a dx,dy de B] nunca aparecendo como o primeiro ponto.
#Para além disso, certos pontos também só aparecem como [A está entre C e B] sendo que esta é a primeira referência de B
#Sei também que certos pontos aparecem mais que uma vez.
#Tenho de alterar a forma como processo o ficheiro de modo a aparecer dic[key] = [[...],[...],...]