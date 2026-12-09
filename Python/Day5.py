import numpy as np
import re

input_real = ['bksp','0->3','*6','7','oct','*8','1','1->9','/2']
input_test = ['9','*9','/2','1->9','oct','bksp']

def convertToOct(value):
    if(value == 0):
        return 0
    res=[]
    while(value>0):
        res.append(str(value%8))
        value = value//8    
    return int("".join(res[::-1]))

""" def convertToOct(value):
    res=[]
    while(value>0):
        res.append(value%8)
        value = value//8    
    return np.sum([v*10**i for i,v in enumerate(res)]) """

def processor(value, key):
    if(key=='bksp'):
            if(value < 10):
                return 0
            else:
                return value//10
    if(key=='oct'):
            return convertToOct(value)
    if(key.isnumeric()):
            return int(key)+10*value
    if(key[0]=='*'):
            return int(key[1:])*value
    if(key[0]=='/'):
            return value//int(key[1:])
    if('->' in key):
        aux = [key[3] if c==key[0] else c for c in str(value)]
        return int("".join(aux))   
    return value

def partOne(input):
    values = [0]
    for key1 in input:
        firstValue = processor(0,key1)
        if(firstValue==0): continue
        values.append(firstValue)
        for key2 in input:
            secondValue = processor(firstValue,key2)
            if(secondValue==0): continue
            values.append(secondValue)
            for key3 in input:
                thirdValue = processor(secondValue,key3)
                values.append(thirdValue)
    return np.sum(np.unique(values))

def partTwo(input, maxDigits):
    values = [0]
    oldValues = [0]
    while True:
        newValues=[]
        for v in oldValues:
            for key in input:
                newValue = processor(v,key)
                if(newValue not in values and newValue//(10**(maxDigits))==0):
                    newValues.append(newValue)
        if(len(newValues)==0):
            break
        oldValues = newValues[:]
        values = np.concatenate([values,np.unique(newValues)]).tolist()

    return np.sum(np.unique(values))



print(partOne(input_real)) #14771
print(partTwo(input_test,4)) #35332647
print(partTwo(input_real,4)) #43203833
