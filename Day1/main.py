nums = {}
mode = 178
with open("list.txt", "r") as file:
    for line in file:
        if int(line) in nums:
            nums[int(line)] += 1
        else:
            nums[int(line)] = 1
        if nums[mode] < nums[int(line)]:
            mode = int(line)
sortedList = sorted(nums.items(), key=lambda x: x[1], reverse=True)
print(nums)
print(mode)
print(sortedList[:3])
print(sortedList[0][0] * sortedList[1][0] * sortedList[2][0])
unsortedList = sorted(nums.items(), key=lambda x: x[1])
print(unsortedList[0][0] * unsortedList[1][0] * unsortedList[2][0])