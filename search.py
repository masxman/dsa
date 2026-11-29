# Linear Search and Binary Search on an Ordered Array

def linear_search(arr, target):
    """
    Sequentially checks each element.
    Returns the index if target is found, otherwise -1.
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
        # Since the array is sorted, if current element exceeds target, it won't exist further
        if arr[i] > target:
            break
    return -1


def binary_search(arr, target):
    """
    Repeatedly divides the search interval in half.
    Returns the index if target is found, otherwise -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Driver code with user input
if __name__ == "__main__":
    # Step 1: Input capacity/size of array
    capacity = int(input("Enter capacity (size) of array: "))

    # Step 2: Input numbers into the array
    arr = []
    print(f"Enter {capacity} sorted numbers:")
    for i in range(capacity):
        num = int(input(f"Element {i+1}: "))
        arr.append(num)

    # Step 3: Input target number to search
    target = int(input("Enter target number to search: "))

    print("\nArray:", arr)
    print("Target:", target)

    # Testing Linear Search
    lin_res = linear_search(arr, target)
    if lin_res != -1:
        print(f"Linear Search: Found at index {lin_res}")
    else:
        print("Linear Search: Not found")

    # Testing Binary Search
    bin_res = binary_search(arr, target)
    if bin_res != -1:
        print(f"Binary Search: Found at index {bin_res}")
    else:
        print("Binary Search: Not found")
