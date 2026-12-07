placeholder = []
with open("input.txt", "r") as f:
    for i in f:
        placeholder.append(i.strip().split())
data = []
for i in placeholder[0]:
   data.append(i)

n = len(data)
results = set()
part2_results = set()

permutations = set()
for i in range(n):
    permutations.add( (data[i],) )
    for j in range(n):    
        permutations.add((data[i], data[j]))
        for x in range(n):
            permutations.add((data[i], data[j], data[x]))


for orders in permutations:
    #print i 
    current_val = [0]

    for button in orders:
        if button == "[bksp]":
            if len(current_val) == 1:
                current_val = [0]
            else:
                current_val = current_val[:-1]
        elif button == "[oct]":
            decimal = ""
            for num in current_val:
                decimal += str(num)
            octal = oct( int(decimal) )

            placehold = ""
            for i in octal:
                if i.isdigit():
                    placehold += i
            placehold = int(placehold)
            current_val = []
            for i in str(placehold):
                current_val.append(int(i))

        elif "->" in button:
            dash = button.index("-")
            num1 = button[1:dash]

            arrow = button.index(">")
            num2 = button[arrow+1:-1]

            for x, number in enumerate(current_val):
                if number == int(num1):
                    current_val[x] = int(num2)

        elif "/" in button:
            current = ""
            for i in current_val:
                current += str(i)

            dividend = int(current)
            divisor = button[2:-1]

            result = dividend // int(divisor)
            current_val = []
            for i in str(result):
                    current_val.append(int(i))

        elif "*" in button:
            current = ""
            for i in current_val:
                current += str(i)
            multiplier = button[2:-1]
            result = int(current) * int(multiplier)
            current_val = []
            for i in str(result):
                current_val.append(int(i))

        else:
            num_to_append = button[1:-1]
            current = int("".join(map(str, current_val)))
            new_val = str(current) + num_to_append
            current_val = list(map(int, new_val))

    final = ""
    for pos in current_val:
        final += str(pos)
    results.add(int(final))

print(sum(results))

