import matplotlib.pyplot as plt

import numpy

class smegma():
    pooPoo = 0
    peePee = 1
    def __init__(self, killSelf=0, loveSelf=999999, hateSelf=-1, id=""):
        self.killSelf = killSelf
        self.loveSelf = loveSelf
        self.hateSelf = hateSelf
        self.id = id
        
dih = dict()
pih = []
for i in range(5):
    newObj = smegma(i,i,i,str(i))
    pih.append(newObj)
    dih[newObj.id] = newObj
    
for i in pih:
    if i == dih[i.id]:
        print("passed")
        
if pih[0] == dih["0"]:
    print(pih[0])
    print(dih["0"])