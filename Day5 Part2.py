
placeholder = []
with open("input.txt", "r") as f:
    for i in f:
        placeholder.append(i.strip().split())

data = placeholder[0]


def press_button(current, button):

    if button == "[bksp]":
        result = current // 10

    elif button == "[oct]":
        result = int(format(current, "o"))

    elif "->" in button:
        num1, num2 = button[1:-1].split("->")

        new_val = ""
        for digit in str(current):
            if digit == num1:
                new_val += num2
            else:
                new_val += digit

        result = int(new_val)

    elif "/" in button:
        divisor = int(button[2:-1])
        result = current // divisor

    elif "*" in button:
        multiplier = int(button[2:-1])
        result = current * multiplier

    else:
        num_to_append = button[1:-1]

        if current == 0:
            result = int(num_to_append)
        else:
            result = int(str(current) + num_to_append)

    if result > 9999:
        return current

    return result


#BREADTH FIRST SEARCH
visited = {0}
queue = [0]

index = 0

while index < len(queue):
    current = queue[index]
    index += 1
    for button in data:
        new_value = press_button(current, button)
        if new_value not in visited:
            visited.add(new_value)
            queue.append(new_value)


print(f"Part 2: {sum(visited)}")
