placeholder = []
with open("input.txt", "r") as f:
    for i in f:
        placeholder.append(i)
data = placeholder[0]
pattern = "roygbv"
current_pos = "r"
distance = 0

for i in data:
    if current_pos == i:
        distance +=6
    else:
        distance += (pattern.index(i)-pattern.index(current_pos) ) % 6
    current_pos = i
print(f"Part 1: {distance}")

#part2
current_pos = "r"
distance2 = 0
data2 = []
record = {"r": 0, "v": 0, "b": 0, "g":0, "y":0, "o":0 }

for i in data:
    record[i] +=1

for i in record:
    for x in range(record[i]):
       data2.append(i)
    
for i in data2:
    if i == current_pos:
        distance2 += 6
    else:
        distance2 += (pattern.index(i)-pattern.index(current_pos) ) % 6
    current_pos = i
print(f"Part 2: {distance2}")
