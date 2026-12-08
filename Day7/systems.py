import numpy as np

input = "input.txt"

names = []
index = {}


def var(name):
    if name not in index:
        index[name] = len(names)
        names.append(name)
    return index[name]

equations = []

def add(coeffs, name, value):
    j = var(name)
    coeffs[j] = coeffs.get(j, 0) + value

with open(input, "r") as file:
    for line in file.read().splitlines():
        i = line.split()
        
        location = i[0]
        coeffs = {}

        match i[2]:
            case "at":
                x, y = map(int, i[3].split(','))
                add(coeffs, location, 1)
                rhs = (x, y)
            case "between":
                add(coeffs, location, 2)
                add(coeffs, i[3], -1)
                add(coeffs, i[5], -1)
                rhs = (0, 0)
            case _:
                dx, dy = map(int, i[2].split(','))
                add(coeffs, location, 1)
                add(coeffs, i[4], -1)
                rhs = (dx, dy)
        equations.append((coeffs, rhs))
M = np.zeros((len(equations), len(names)))
RHS = np.zeros((len(equations), 2))
for r, (coeffs, rhs) in enumerate(equations):
    for j, c in coeffs.items():
        M[r, j] = c
    RHS[r] = rhs

sol, residuals, rank, _ = np.linalg.lstsq(M, RHS, rcond=None)

_, _, Vt = np.linalg.svd(M, full_matrices=True)
null_space = Vt[rank:]          
for j, name in enumerate(names):
    if null_space.size == 0 or np.allclose(null_space[:, j], 0):
        print(f"{name}: {sol[j][0]:.1f}, {sol[j][1]:.1f}")
    else:
        print(f"{name}: na")
