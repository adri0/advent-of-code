from collections import deque

with open("input.txt") as f:
    buttons = list(map(lambda b: b[1:-1], f.read().split()))


def press(button: str, value: int) -> int:
    result: int

    if button == "bksp":
        result = int(str(value)[:-1] or "0")
    elif button == "oct":
        result = int(oct(value)[2:])
    elif button.startswith("/"):
        result = value // int(button[1:])
    elif button.startswith("*"):
        result = value * int(button[1:])
    elif button.isnumeric():
        result = int(str(value) + button)
    elif "->" in button:
        from_, to_ = button.split("->")
        result = int(str(value).replace(from_, to_))
    else:
        raise ValueError("Invalid button")

    return result if len(str(result)) <= 4 else value


seen = set([0])
queue = deque([0])

while queue:
    display = queue.pop()
    for button in buttons:
        new_val = press(button, display)
        if new_val not in seen:
            queue.append(new_val)
            seen.add(display)


print(sum(seen))
