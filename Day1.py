data = []
with open("input.txt", "r") as f:
    for i in f:
        data.append(i.strip())
record = {}

for i in data:
    if i not in record:
        record[i] = 1
    else:
        record[i] +=1

id_count = []
for i in record:
    id_count.append(int(record[i]))
id_count = sorted(id_count)
highest_three_items =  id_count[-3:]
lowest_three_items = id_count[:3]

q1 = 1
q2 = 1
for i in record:
    if int(record[i]) in highest_three_items:
        q1 *= int(i)
    elif int(record[i]) in lowest_three_items:
        q2 *= int(i)

print(f"Part 1: {q1}")
print(f"Part 2: {q2}")
