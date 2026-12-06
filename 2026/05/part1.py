from itertools import combinations_with_replacement, permutations

with open("input.txt") as f:
    buttons = list(map(lambda b: b[1:-1], f.read().split()))


def press(button: str, value: int) -> int:
    if button == "bksp":
        return int(str(value)[:-1] or "0")
    elif button == "oct":
        return int(oct(value)[2:])
    elif button.startswith("/"):
        return value // int(button[1:])
    elif button.startswith("*"):
        return value * int(button[1:])
    elif button.isnumeric():
        return int(str(value) + button)
    elif "->" in button:
        from_, to_ = button.split("->")
        return int(str(value).replace(from_, to_))
    else:
        raise ValueError("Invalid button")


def press_sequence(sequence: list[str]) -> int:
    value = 0
    for button in sequence:
        value = press(button, value)
    return value


n = set()
for i in range(4):
    for sequences in combinations_with_replacement(buttons, i):
        for sequence in permutations(sequences):
            n.add(press_sequence(sequence))


print(sum(n))
