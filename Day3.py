placeholder = []
with open("input.txt", "r") as f:
    for i in f:
        placeholder.append(i.strip().split("\n"))
data = []
for i in placeholder:
    data.extend(i)

x,y = (0,0)
squares = 0
diagonals = set()

for y, row in enumerate(data):
    items = []
    for loc in row:
         for item in loc:
              items.append(item)
    
    for x, item in enumerate(items):
    
        if data[y][x] == "#":
            #part 1
            for i in (data[y][x+1:]):
                counter +=1
                if i == "#":
                    if y+counter <= len(data) - 1:
                        if data[y+counter][x] == "#" and data[y+counter][x+counter] == "#":
                            squares +=1

            #part 2
            for y2,row2 in enumerate(data):
                for x2, item2 in enumerate(row2):
                    if item2 == "#" and (x2, y2) != (x,y):
                        difference_x = x2 - x
                        difference_y = y2 - y

                        a = (x,y)
                        b = (x2, y2)
                        c = ( (x+difference_y) , (y-difference_x))
                        d = ((x2+difference_y), (y2-difference_x))

                        #other direction
                        c2 = (x - difference_y, y + difference_x)
                        d2 = (x2 - difference_y, y2 + difference_x)

                        square = tuple(sorted([a,b,c,d]))
                        square_reverse = tuple(sorted([a,b,c2,d2]))

                        diagonals.add(square)
                        diagonals.add(square_reverse)
                        
        counter = 0

checker = 0
total_diagonals = 0

for i in diagonals:
    for coord in i:
        if (0 <= coord[0] <= len(data)-1) and (0 <= coord[1] <= len(data[0])-1):
            x = coord[0]
            y = coord[1]
            if data[y][x] == "#":
                checker +=1
        else:
            break

    if checker == len(i):
        total_diagonals +=1
    checker = 0

print(f"Part 1: {squares}")
print(f"Part 2: {total_diagonals}")
