import sys
sys.setrecursionlimit(10000)

def process (i):
    res = 0
    for command in i:
        if len(command) == 1:
            if res == 0:
                res = int(command)
            else:
                res = int(str(res) + command)
        elif command[0] == '*':
            res *= int(command[1:])
        elif command[0] == '/':
                    res = res // int(command[1:])
        elif command[1] == '-':
            tmp = str(res)
            res = int(tmp.replace(command[0],command[3]))
        elif command == "oct":
            res = int(oct(int(res))[2:])
        else:
            if len(str(res)) == 1:
                res = 0
            else:
                res = int(str(res)[:-1])
    return res

def solve1(instruct):
    m = {}
    res = 0
    for l in range (1, 3+1):
        
        for num in range(len(instruct) ** l):
            digits = []
            temp = num

            for _ in range(l):
                digits.append(temp % len(instruct) )
                temp //= len(instruct) 

            digits.reverse()

            instructionSet = [instruct[d] for d in digits]

            processedResult = process(instructionSet)

            if processedResult not in m:
                res += processedResult
                m[processedResult] = True

            #print(instructionSet)
    return res

m2 = {}

def solve2(q):
    result = process(q)
    print("Depth:", len(q), "Result:", result)
    if len(str(result)) > 4:
        return 0
    if result in m2:
        return 0
    m2[result] = True

    total = result

    for i in instructions:
        q.append(i)
        total += solve2(q)
        q.pop()
    return total


line = ""
with open("input.txt", "r") as file:
    line = file.read()
line =  line.replace("[", "")
line =  line.replace("]", "")
instructions = line.split()



#print(instructions)

#print(instructions)
#print(solve1(instructions))
print(solve2(['0']))