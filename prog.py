def binary_search(nums, target):
    # MISTAKE 1: You forgot to define starting low and high at the top
    low = 0
    high = len(nums) - 1

    while low <= high:
        # MISTAKE 2: You put 'mid' BEFORE the while loop. 
        # It must be INSIDE the loop so it recalculates on every pass!
        mid = (high + low) // 2

        if nums[mid] == target:
            # MISTAKE 3: You wrote 'return target'. Always return the index 'mid'!
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    # MISTAKE 4: You forgot 'return -1' outside the while loop at the end
    return -1


# MISTAKE 1: No spaces in function names (use bubble_sort, not bubble sort)
def bubble_sort(nums):
    # MISTAKE 2: You wrote 'range(nums - 1, 0, -1)'. You must use 'len(nums) - 1'
    for i in range(len(nums) - 1, 0, -1):
        # MISTAKE 3: You wrote 'range(j)'. The inner loop must run up to 'range(i)'
        for j in range(i):
            # MISTAKE 4: You used '<'. Use '>' to swap when the left number is bigger
            if nums[j] > nums[j + 1]:
                # MISTAKE 5: Swap the list values (nums[j]), not the index numbers (j)
                temp = nums[j]
                nums[j] = nums[j + 1]
                nums[j + 1] = temp









# MISTAKE 1: Don't forget the colon ':' at the end of def
def sel_sort(nums):
    for i in range(len(nums) - 1):
        minpos = i
        for j in range(i, len(nums)):
            # MISTAKE 2: Don't forget the colon ':' at the end of if
            if nums[j] < nums[minpos]:
                # MISTAKE 3: You forgot 'minpos = j'! 
                # The inner 'j' loop ONLY updates minpos; it never swaps.
                minpos = j

        # MISTAKE 4: Outside the 'j' loop, swap nums[i] and nums[minpos] (NOT nums[j])
        temp = nums[i]
        nums[i] = nums[minpos]
        nums[minpos] = temp







def recursive_bin(nums, target, high, low):
    # MISTAKE 1: NEVER write 'low = 0' or 'high = len(nums) - 1' inside the recursive function!
    # That resets your boundaries on every call and causes an infinite loop.

    # MISTAKE 2: Put the base case check FIRST before calculating mid (and watch 'return' spelling)
    if low > high:
        return -1

    mid = (high + low) // 2

    if nums[mid] == target:
        # MISTAKE 3: You wrote 'return nums[mid]'. Just return the index 'mid'!
        return mid
    elif nums[mid] < target:
        return recursive_bin(nums, target, high, mid + 1)
    # MISTAKE 4: Don't forget the colon ':' after else
    else:
        return recursive_bin(nums, target, mid - 1, low)

    # MISTAKE 5: No need for an extra 'return -1' at the bottom (line 6 already handles it)
