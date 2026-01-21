file_path = "input.txt"
input = []
with open(file_path, "r") as file:
    for line in file:
        line = line.strip()
        input.append((line[0], int(line[1:])))

# part 1
password1 = 0
point = 50
for i in input:
    if i[0] == "L":
        point = (point - i[1] + 100) % 100
    else:
        point = (point + i[1]) % 100
    if point == 0:
        password1 += 1
print(password1)

# part 2
password2 = 0
point = 50
for direction, amount in input:
    for i in range(amount):
        if direction == "L":
            point = (point - 1 + 100) % 100
        else:
            point = (point + 1) % 100
        if point == 0:
            password2 += 1
print(password2)
