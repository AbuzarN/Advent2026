input = "input.txt"
grid = None
printTime = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13 }
IN = {'F': 'rd', '7': 'ld', 'L': 'ur', 'J': 'ul', '|': 'ud', '-': 'lr'}
MOVE = {'u': (-1, 0), 'd': (1, 0), 'l': (0, -1), 'r': (0, 1)}
OUT = {'u': 'd', 'd': 'u', 'l': 'r', 'r': 'l'}

class Cell:
    def __init__(self, id):
        self.id = id
        self.states = {'F', '7', 'L', 'J', '|', '-'} if id == '.' else set()
    def resolve(self):
        if len(self.states) == 1:
            self.id = list(self.states)[0]
            self.zeroStates()
            return True
        return False

    def options(self):
        return self.states if self.states else {self.id}
    
    def zeroStates(self):
        self.states = set()

def findTime(board):
    res = 0
    for i in range(d):
        for j in range(d):
            if board[i][j].id in printTime:
                res += printTime[board[i][j].id] * ( 1 + i + j * 1000)
                
    return res 

def copyBoard(board):
    new = []
    for row in board:
        newRow = []
        for c in row:
            n = Cell.__new__(Cell)   # make a Cell without running __init__
            n.id = c.id
            n.states = set(c.states)
            newRow.append(n)
        new.append(newRow)
    return new


def printGrid(board):
    for i in range(d):
        for j in range(d):
            tmpCell = board[i][j]
            print(tmpCell.id, end=" ") 
        print()

def lowestEntropy(board):
    d = len(board)
    x,y = -1,-1
    maxEntropy = 10
    for i in range(d):
        for j in range(d):
            if board[i][j].id != '.':
                continue
            if len(board[i][j].states) < maxEntropy:
                x,y = i,j
                maxEntropy = len(board[i][j].states)
    return x,y

def hasSmallLoop(board, pipes):
    seen = set()
    for si in range(d):
        for sj in range(d):
            if (si, sj) in seen or board[si][sj].id not in IN:
                continue
            seen.add((si, sj))
            i, j = si, sj
            out = IN[board[i][j].id][0]
            n = 1
            while True:
                di, dj = MOVE[out]
                i, j = i + di, j + dj
                if (i, j) == (si, sj):
                    if n < pipes:
                        return True
                    break
                tile = board[i][j].id
                if tile not in IN:
                    break
                seen.add((i, j))
                n += 1
                out = IN[tile].replace(OUT[out], '')
    return False
'''
def followTrace(board):
    pipes = 0
    si, sj = -1, -1
    for r in range(d):
        for c in range(d):
            if board[r][c].id != '#':
                pipes += 1
                if si == -1:
                    si, sj = r, c

    n = 1
    i, j = si, sj + 1
    preDir = 'l'

    while not (i == si and j == sj):
        if n > pipes:
            return False
        instruct = board[i][j].id
        if instruct == 'F':
            if preDir == 'd':
                j += 1
                preDir = 'l'
            else:
                i += 1
                preDir = 'u'
        elif instruct == '7':
            if preDir == 'd':
                j -= 1
                preDir = 'r'
            else:
                i += 1
                preDir = 'u'
        elif instruct == 'L':
            if preDir == 'u':
                j += 1
                preDir = 'l'
            else:
                i -= 1
                preDir = 'd'
        elif instruct == 'J':
            if preDir == 'u':
                j -= 1
                preDir = 'r'
            else:
                i -= 1
                preDir = 'd'
        elif instruct == '|':
            if preDir == 'u':
                i += 1
                preDir = 'u'
            else:
                i -= 1
                preDir = 'd'
        elif instruct == '-':
            if preDir == 'l':
                j += 1
                preDir = 'l'
            else:
                j -= 1
                preDir = 'r'
        else:
            return False
        n += 1

    return n == pipes
'''
'''
for i in range(d):
    for j in range(d):
        tmpCell = grid[i][j]
        if tmpCell.id == '#':
            
            if i != 0:
                tmpCell2 = grid[i-1][j]

                tmpCell2.states.discard('F')
                tmpCell2.states.discard('7')
                tmpCell2.states.discard('|')
                tmpCell2.resolve()
            
            if i != d-1:
                tmpCell2 = grid[i+1][j]

                tmpCell2.states.discard('L')
                tmpCell2.states.discard('J')
                tmpCell2.states.discard('|')
                tmpCell2.resolve()
            
            if j != 0:
                tmpCell2 = grid[i][j-1]

                tmpCell2.states.discard('F')
                tmpCell2.states.discard('L')
                tmpCell2.states.discard('-')
                tmpCell2.resolve()
            
            if j != d-1:
                tmpCell2 = grid[i][j+1]
                tmpCell2.states.discard('7')
                tmpCell2.states.discard('J')
                tmpCell2.states.discard('-')
                tmpCell2.resolve()
'''

def propagate(board):
    d = len(board)
    left = sum(1 for row in board for cell in row if cell.id == '.')
    print(left)
    changed =  True
    while changed:
        changed = False
        for i in range(d):
            for j in range(d):
            #print(str(i) + "  " + str(j))
                tmpCell = board[i][j]
                if tmpCell.id != '.':
                    continue
                '''
            if (i !=0 and i != d-1) and (board[i-1][j].id in ['F', '7', '|']) and (board[i+1][j].id in ['J' , 'L' , '|']): 
                tmpCell.id = '|'
                tmpCell.zeroStates()
                changed = True
                continue
            if (j !=0 and j != d-1) and (board[i][j-1].id in ['F', 'L', '-']) and (board[i][j+1].id in ['J' , '7' , '-']): 
                tmpCell.id = '-'
                tmpCell.zeroStates()
                changed = True
                continue
            '''
                before = len(tmpCell.states)

                if i != 0:  # above
                    op = board[i-1][j].options()
                    if op <= {'F', '7', '|'}:
                        tmpCell.states -= {'F', '7', '-'}
                    if op <= {'J', 'L', '-', '#'}:
                        tmpCell.states -= {'J', 'L', '|'}

                if i != d-1:  # below
                    op = board[i+1][j].options()
                    if op <= {'J', 'L', '|'}:
                        tmpCell.states -= {'J', 'L', '-'}
                    if op <= {'F', '7', '-', '#'}:
                        tmpCell.states -= {'F', '7', '|'}

                if j != 0:  # left
                    op = board[i][j-1].options()
                    if op <= {'F', 'L', '-'}:
                        tmpCell.states -= {'F', 'L', '|'}
                    if op <= {'J', '7', '|', '#'}:    
                        tmpCell.states -= {'J', '7', '-'}

                if j != d-1:  # right
                    op = board[i][j+1].options()
                    if op <= {'J', '7', '-'}:
                        tmpCell.states -= {'J', '7', '|'}
                    if op <= {'F', 'L', '|', '#'}:
                        tmpCell.states -= {'F', 'L', '-'}

                if len(tmpCell.states) < before:
                    changed = True
                tmpCell.resolve()
    return board

def recurse(board):
    propagate(board)
    if hasSmallLoop(board, SPACES):
        return board, False
    
    x,y = lowestEntropy(board)

    if x == -1:
        return board, True
        
    options = list(board[x][y].states) 

    for _ in options:
        tmp = copyBoard(board)
        tmp[x][y].id = _
        tmp[x][y].zeroStates()
        tmp, found = recurse(tmp)
        if found:
            return tmp, True
    return board, False


            
    

lines = None
with open(input, "r") as file:
    lines = file.read()
    lines = lines.split()

d = len(lines)
grid = [[0 for _ in range(d)] for _ in range(d)]

for i in range(d):
    for j in range(d):
        grid[i][j] = Cell(lines[i][j])

if grid[0][0].id != '#':
    grid[0][0].id = 'F'
    grid[0][0].states = set()

if grid[0][d-1].id != '#':
    grid[0][d-1].id = '7'
    grid[0][d-1].states = set()

if grid[d-1][0].id != '#':
    grid[d-1][0].id = 'L'
    grid[d-1][0].states = set()

if grid[d-1][d-1].id != '#':
    grid[d-1][d-1].id = 'J'
    grid[d-1][d-1].states = set()


for _ in range(d):
    grid[0][_].states.discard('L')
    grid[0][_].states.discard('J')
    grid[0][_].states.discard('|')

    grid[d-1][_].states.discard('F')
    grid[d-1][_].states.discard('7')
    grid[d-1][_].states.discard('|')
    

    grid[_][0].states.discard('7')
    grid[_][0].states.discard('J')
    grid[_][0].states.discard('-')

    grid[_][d-1].states.discard('F')
    grid[_][d-1].states.discard('L')
    grid[_][d-1].states.discard('-')

SPACES = 0
for x in grid:
    for y in x:
        if y.id != '#':
            SPACES += 1

grid, _ = recurse(grid)
printGrid(grid)
print(findTime(grid))