from collections import Counter

def get_input(path):
    with open(path, "r") as f:
        return f.read().splitlines()


if __name__ == '__main__':
    input_raw = get_input("input.txt")
    most_common_list = Counter(input_raw).most_common(3)

    result = int(most_common_list[0][0])
    for val in range(1, len(most_common_list)):
        result = result * int(most_common_list[val][0])

    print(result)
