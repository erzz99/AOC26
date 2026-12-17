import heapq
from collections import Counter

def get_input(path: str) -> list[str]:
    with open(path, "r") as f:
        return f.read().splitlines()

def multiply_values(list_nums) -> int:
    result = int(list_nums[0][0])
    for val in range(1, len(list_nums)):
        result = result * int(list_nums[val][0])
    return result


if __name__ == '__main__':
    input_raw = get_input("input.txt")
    items_counter = Counter(input_raw)

    # passing counter.items() to heaps gives (element, count) tuples similar to common
    # heaps faster and preferred where you have large n (input and counter)
    # and small k (3 most common)
    # common runtime -  O(N log n) - sorts every item
    # heap runtime - O(N log k) - maintains small heap of size k in one pass

    most_common_list = items_counter.most_common(3)
    most_common_result = multiply_values(most_common_list)
    heap_common_list = heapq.nlargest(3, items_counter.items(), key=lambda x:x[1])
    heap_common_result = multiply_values(heap_common_list)
    print(f"Using counter most common: {most_common_result} is the answer")
    print(f"Using heap most common : {heap_common_result} is the answer")

    least_common_list = items_counter.most_common()[:-4:-1]
    least_common_result = multiply_values(least_common_list)
    heap__least_common_list = heapq.nsmallest(3, items_counter.items(), key=lambda x:x[1])
    heap__least_common_result = multiply_values(heap__least_common_list)
    print(f"Using counter least common:{least_common_result} is the answer")
    print(f"Using heap least common: {heap__least_common_result} is the answer")