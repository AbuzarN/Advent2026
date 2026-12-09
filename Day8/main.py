input = "input.txt"
with open(input, "r") as file:
    lines = file.read()
lines = lines.split()
seed = lines[1]
start = int(lines[4])
length = int(lines[7])

def solution(seed):
    string = seed
    i = 0
    while len(string) < start + length:
        string += string[i:2*i + 1][::-1] 
        i+=1
    return string

#print(string)

def sizeOfSting(num, seed):
    return (num*(num-1)/2)+len(seed)

def findLength():
    targetLength = len(seed) + start + length
    mi = 0
    ma = 100000000
    m = -1

    while abs(mi - ma) > .000000005:
        m =  (mi + ma)/2
        #print(m)
        if sizeOfSting(m, seed) < targetLength:
            mi = m
        elif sizeOfSting(m,seed) > targetLength:
            ma = m
        else:
            return m
    return m

from math import isqrt

def reverse(p, l ):
    q = p - l
    return (-1 + isqrt(1+8*q))//2

def undo(p, seed):
    l = len(seed)
    while p>=l:
        i = reverse(p,l)
        j = p - (len(seed) + i*(i+1)//2)
        p = 2 * i - j
    return seed[p]
    
def solution2(seed, start,length):
    s= ""
    for _ in range(length):
        s += undo(start-1+_, seed)
    return s

start += 100000000000000

#n = int(findLength())
#print(n)
#sol2=solution2(seed, n)
#diff = start + len(seed) - len(sol2)

print(solution2(seed, start, length))


#sol = solution2(seed)
#n = 14142137
#print((n*(n-1)/2)+8)
#print(len(sol))
#print(sol[start - 1:start+length - 1])
#
#print(solution(seed)[start - 1:start+length - 1])
