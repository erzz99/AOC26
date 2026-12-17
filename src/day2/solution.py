from collections import Counter

colors = { 'r' : 1, 'o' : 2, 'y' : 3, 'g' : 4, 'b' : 5, 'v' : 6 }
flipped = { v : k for k, v in colors.items()}

def read_input(path: str) -> str:
    with open(path, "r") as f:
        return "".join(f.read().split())

def evaluate_result(s: str, i: int) -> int:
    if colors[s] == i:
        return 6
    elif colors[s] > i:
        steps = colors[s] - i
        return steps
    else:
        steps = 6 - (i - colors[s])
        return steps

def total_distance_travelled(input_str : str ) -> int:
    result = 0
    # initialize i = 1 because we always start from red
    i = 1

    for s in input_str:
        step = evaluate_result(s, i)
        result += step
        i = colors[s]

    return result

def max_possible_distance(input_str: str) -> int:
    str_occurrences = Counter(input_str)
    i = 1
    curr = 1
    result = 0

    while str_occurrences:
        if flipped[curr] in str_occurrences:
            if str_occurrences[flipped[curr]] > 0:
                step = evaluate_result(flipped[curr], i)
                result += step
                str_occurrences[flipped[curr]] -= 1
                i = curr
            else:
                del str_occurrences[flipped[curr]]

        else:
            curr = 6 if curr == 1 else curr - 1

    return result


if __name__ == "__main__":

    input_program = read_input("input.txt")

    total_distance = total_distance_travelled(input_program)
    max_distance = max_possible_distance(input_program)

    print(f"total distance travelled: {total_distance}")
    print(f"max distance travelled: {max_distance}")
