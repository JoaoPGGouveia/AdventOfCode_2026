def generateInstructions(filename):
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
        return dic, r

d = generateInstructions('day7_input.txt')
print(d)
d,r = processInstruction(d,'SHOVEL')
print(r)
d,r = processInstruction(d,'DMQ')
print(r)