placeholder = []
with open("input.txt", "r") as f:
    for i in f:
        placeholder.append(i.strip().split("\n"))
data = []
for i in placeholder:
    data.append(i[0])
#order - roygbv

total = 0
complex = []
for i in data:
    if len(set(i)) == 1: # repeat one letter
        total +=1
    elif len(set(i)) == 2 and "?" in set(i):  #question marks and one letter, so repeat one letter
        total +=1
    else:
        complex.append(i)

def check(barcode):
    for i in range(1, len(barcode)+1):
        valid = True
        instructions = ["?"] * i
        for b in range(i):
            if barcode[b] != "?":
                instructions += barcode[b]
            else:
                instructions += "r"

        for x in range(len(barcode)):
            if barcode[x] != "?":
                new = x % i

                if instructions[new] == "?":
                    instructions[new] = barcode[x]
                elif instructions[new] != barcode[x]:
                    valid = False
                    break
                
        if valid == True:
            return i

for i in complex:
    total += check(i)

print(f"Part 1: {total}")

#part 2:

long_string = ""
for i in data:
    long_string += i

print(f"Part 2: {check(long_string)}")            
