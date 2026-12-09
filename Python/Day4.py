'''
rgbrgbrgbr  -> "rgb"    3 
?rv         -> "vr"     2
o??v???y    -> "o*yv*"  5
??bg?v??    -> "*vbg"   4
??b?????    -> "b"      1
???         -> "*"      1
'''
def compareCodes(c1,c2):
    if(len(c1)!=len(c2)):
        return False
    for i in range(len(c1)):
        if(c1[i]!='?' and c2[i]!='?' and c1[i]!=c2[i]):
            return False
    return True

def mergeCodes(c1,c2):
    if(not compareCodes(c1,c2)):
       return c1
    return "".join([c2[i] if c1[i]=='?' else v for i,v in enumerate(c1)])

def minNumber(s):
    minNum = 0
    idxs = [i for i,c in enumerate(s) if c!='?']
    if(len(idxs)<=1):
        return 1
    i=0
    while i < len(s):
        found=True
        probe = s[:i+1]
        aux = s
        while(len(aux)%(i+1)!=0):
            aux+='?'
        #print(f'probe - {probe} | aux - {aux}')
        for j in range((i+1),len(aux)-i,(i+1)):
            probe2 = aux[j:j+(i+1)]
            #print(f'{probe} - {probe2}')
            if(compareCodes(probe,probe2)):
                probe = mergeCodes(probe,probe2)
            else:
                found=False 
                break
        #print(f'O j deu {j} e deveria ter dado {len(aux)-(i+1)}')
        if(found):
            return i+1
        i+=1

    return len(s)

def main(filename):
    res=0
    with open(filename, "r") as file:
        for line in file.readlines():
            res+=minNumber(line.strip('\n'))
    return res
# Tests
""" print(f'{minNumber("rgbrgbrgbr")} - 3')
print(f'{minNumber("?rv")} - 2')
print(f'{minNumber("o??v???y")} - 5')
print(f'{minNumber("??bg?v??")} - 4')
print(f'{minNumber("??b?????")} - 1')
print(f'{minNumber("???")} - 1') """

# Part One
print(main("day4_input_ns.txt"))

# Part Two
print(main("day4_input.txt"))

