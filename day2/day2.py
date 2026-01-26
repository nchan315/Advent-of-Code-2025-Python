file_path = "input.txt"
input = []
with open(file_path, "r") as file:
    for line in file:
        line = line.strip()
        line = line.split(",")
        for l in line:
            input.append(l.split("-"))

# part 1
sum1 = 0
for i in input:
    start = int(i[0])
    stop = int(i[1])
    for j in range(start, stop + 1):
        digits = len(str(j))
        if digits % 2:
            continue
        k = digits / 2
        if j // (10 ** k) == j % (10 ** k):
            sum1 += j
print(sum1)

# part 2
sum2 = 0
for i in input:
    start = int(i[0])
    stop = int(i[1])
    for j in range(start, stop + 1):
        sj = str(j)
        n = len(sj)
        if n <= 1:
            continue
        for k in range(1, n // 2 + 1):
            substring = sj[:k]
            if sj.replace(substring, "") == "":
                sum2 += j
                break
print(sum2)
