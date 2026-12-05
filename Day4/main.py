barcodes = []
with open("input.txt", "r") as file:
    lines = file.read().splitlines()
    for line in lines:
        barcodes.append(line)

def match(solution, barcode):
    longAhhString = solution * 30
    #print(longAhhString)
    #print(barcode)
    for i in range(len(barcode)):
        if barcode[i] != '?' and barcode[i] != longAhhString[i]:
            return False
    return True

def solve(b):
    letters = list(set(b) - {'?'})
    #print(letters)
    barcodeLength = len(b)
    letterLength = len(letters)

    if len(letters) == 0: return 1

    for l in range (letterLength, barcodeLength + 1):
        for num in range(letterLength ** l):
            digits = []
            temp = num

            for _ in range(l):
                digits.append(temp % letterLength)
                temp //= letterLength

            digits.reverse()

            possibleBarcode = ''.join(letters[d] for d in digits)

            if set(possibleBarcode) == set(letters):
                #print(possibleBarcode)
                if match(possibleBarcode, b):
                    return len(possibleBarcode)


def solve2(b):
    for l in range(7, len(b)):
        repeatedSequence = list(b[:l])
        valid = True

        for i in range(l, len(b)):
            if repeatedSequence[i%l] == '?':
                repeatedSequence[i%l] = b[i]

            elif repeatedSequence[i%l] != b[i] and b[i] != '?':
                valid = False
                break
        
        if valid:
            print("".join(repeatedSequence))
            return l
    return "If this returns I failed lol"


res = 0

'''
for _ in barcodes:
    print(_)
    res += solve(_)
'''
bigAhhBarcode = "".join(barcodes)
#print(solve(bigAhhBarcode))
print(solve2(bigAhhBarcode))
print(res)