input = "input.txt"
knowledgeBase = {}

def printKb():
    for key in knowledgeBase.keys():
        tmp = knowledgeBase[key]
        print(key + ": cords " + str(tmp.cords) + " instrunction " + str(tmp.instruction) + " opA " + str(tmp.opA) + " opB " + str(tmp.opB) + " dep "+ str(tmp.dependent) )


class Nib:
    def __init__(self, id):
        self.cords = None
        self.instruction = None
        self.opA = None
        self.opB = None
        self.dependent = None
        self.id = id
    
    def resolveDependent(self):
        if self.dependent:
            for i in self.dependent:
                knowledgeBase[i].resolve()

    def resolve(self):
        if self.instruction == "between":
            kA = knowledgeBase[self.opA]
            kb = knowledgeBase[self.opB]
            if kA.cords and kb.cords:
                self.cords = [ (kA.cords[0] + kb.cords[0])/2 , (kA.cords[1] + kb.cords[1])/2]
                self.resolveDependent()
        elif self.instruction == None: # at
            self.resolveDependent()
        else: #adding
            kA = knowledgeBase[self.opA]
            if kA.cords:
                instrunct = self.instruction.split(',')
                #print()
                #print(instrunct)
                for _ in range(len(instrunct)):
                    instrunct[_] = int(instrunct[_])
                self.cords = [ kA.cords[0] + instrunct[0] , kA.cords[1] + instrunct[1]]
                #print("cords  " )
                #print(self.cords)
                self.resolveDependent()
            else:
                kA.dependent.add(self.id)

            
        


def createDependent(tibit, dependent):
    if tibit not in knowledgeBase:
        knowledgeBase[tibit] = Nib(tibit)
    if knowledgeBase[tibit].dependent is None:
        knowledgeBase[tibit].dependent = set()
    knowledgeBase[tibit].dependent.add(dependent)


with open(input, "r") as file:
    lines = file.read().splitlines()
    for line in lines:
        i = line.split()
        #print(i)
        location = i[0]
        if location not in knowledgeBase:
            knowledgeBase[location] = Nib(location)
        currentLocation = knowledgeBase[location]
        #print(line)
        match i[2]:
            case "at":
                cordParse = i[3].split(',')
                for _ in range(len(cordParse)):
                    cordParse[_] = int(cordParse[_])
                currentLocation.cords = cordParse
                currentLocation.resolve()
            case "between":
                opA, opB = i[3], i[5]

                createDependent(opA, location)
                createDependent(opB, location)
                    
                currentLocation.instruction = i[2]
                currentLocation.opA = opA
                currentLocation.opB = opB
                currentLocation.resolve()
                

            case _:

                opA = i[4]
                currentLocation.instruction = i[2]
                currentLocation.opA = opA
                createDependent(opA, location)
                currentLocation.resolve()
printKb()
print(knowledgeBase["SHOVEL"].cords)
#print(knowledgeBase["X"].opA)
#print(knowledgeBase["WJSJP"].cords)
#for key in knowledgeBase.keys():
#    if knowledgeBase[key].cords:
#        print(knowledgeBase[key].cords)

            
