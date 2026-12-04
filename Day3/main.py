o = 141
grid = [[0 for _ in range(o)] for _ in range(o)]



lst = ["t12.txt", "t13.txt", "input.txt"]
#lst = ["input.txt"]
def solve (input):
    grid = [[0 for _ in range(o)] for _ in range(o)]
    i = 0
    with open(input,"r") as file:
        lines = file.read().splitlines()
    for line in lines:
        for j in range(len(line)):
            grid[i][j] = line[j]
        i += 1

    squares = 0
    for i in range (len(grid)):
        for j in range (len(grid[i])):
            if grid[i][j] == '#':
                for k in range(j+1, len(grid[i])):
                    if i + k - j >= len(grid[i]):
                        continue
                    if grid[i][k] == '#' and grid[i+(k-j)][j] == '#' and grid[i+(k-j)][k] == '#':
                        #print("Q1: " + str(i) + "," + str(j) + " Q2: " + str(i) + "," + str(k) + " Q3: " + str(i+(k-j)) + "," + str(j) + " Q4: " + str(i+(k-j)) + "," + str(k))
                        squares += 1
    print(grid)
    return(squares)

def solve2 (input):
    grid = [[0 for _ in range(o)] for _ in range(o)]
    i = 0
    with open(input,"r") as file:
        lines = file.read().splitlines()
    for line in lines:
        for j in range(len(line)):
            grid[i][j] = line[j]
        i += 1
    
    squares = 0
    for i in range (len(grid)):
        for j in range (len(grid[i])):
            if grid[i][j] == '#':
                for k in range(1, len(grid[i]) - j ):
                    for l in range(len(grid)):
                        if (i + l >= len(grid) or j + k >= len(grid[i]) or i + l + k >= len(grid) or j + k - l < 0 or j + k - l >= len(grid[i]) or i + k >= len(grid) or j - l < 0):
                            continue
                        if (grid[i + l][j + k] == '#' and grid[i + l + k][j + k - l] == '#' and grid[i + k][j - l] == '#'):
                            #print("Q1: " + str(i) + "," + str(j) + " Q2: " + str(i) + "," + str(k) + " Q3: " + str(i+(k-j)) + "," + str(j) + " Q4: " + str(i+(k-j)) + "," + str(k))
                            squares += 1
    return squares

for _ in lst:
    #print(solve(_))
    print(solve2(_))