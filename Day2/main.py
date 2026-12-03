class Node:
    def __init__(self, color):
        self.color = color
        self.next = None

def instructionsToSteps (s):
    r = Node("r")
    o = Node("o")
    y = Node("y")
    g = Node("g")
    b = Node("b")
    v = Node("v")

    r.next = o
    o.next = y
    y.next = g
    g.next = b
    b.next = v
    v.next = r

    start = r
    steps = 0
    for i in s:
        start = start.next
        steps += 1
        while start.color != i:
            start = start.next
            steps += 1
    return steps

instructions = ""
with open("input.txt", "r") as file:
    instructions = file.read()
print(instructionsToSteps(instructions))
nums = [0] * 6
for i in instructions:
    if i == 'r':
        nums[0] += 1
    if i == 'o':
        nums[1] += 1
    if i == 'y':
        nums[2] += 1
    if i == 'g':
        nums[3] += 1
    if i == 'b':
        nums[4] += 1
    if i == 'v':
        nums[5] += 1
updatedStr = ('r' * nums[0]) + ('v' * nums[5]) + ('b' * nums[4]) + ('g' * nums[3]) + ('y' * nums[2]) + ('o' * nums[1]) 
print(instructionsToSteps(updatedStr))
