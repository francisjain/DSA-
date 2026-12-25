# Given an array of integers arr[], the task is to find the first equilibrium point in the array.

# The equilibrium point in an array is an index (0-based indexing) such that the sum of all elements before that index is the same as the sum of elements after it. Return -1 if no such point exists. 

# Examples:

# Input: arr[] = [1, 2, 0, 3]
# Output: 2 
# Explanation: The sum of left of index 2 is 1 + 2 = 3 and sum on right of index 2 is 3.
# Input: arr[] = [1, 1, 1, 1]
# Output: -1
# Explanation: There is no equilibrium index in the array.
# Input: arr[] = [-7, 1, 5, 2, -4, 3, 0]
# Output: 3
# Explanation: The sum of left of index 3 is -7 + 1 + 5 = -1 and sum on right of index 3 is -4 + 3 + 0 = -1.
# Constraints:

# 3 ≤ arr.size() ≤ 105
# -104 ≤ arr[i] ≤ 104


def findEquilibrium( arr):
    prefixsum = [0 for i in range(len(arr))]
    suffixsum = [0 for i in range(len(arr))]
    n = len(arr)

    # prefixsum[i] = arr[0] + ... + arr[i]
    prefixsum[0] = arr[0]
    for i in range(1, n):
        prefixsum[i] = prefixsum[i - 1] + arr[i]

    # suffixsum[i] = arr[i] + ... + arr[n-1]  (built from the right)
    suffixsum[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        suffixsum[i] = suffixsum[i + 1] + arr[i]

    print(prefixsum, "prefix")
    print(suffixsum, "suffix")

    # both include arr[i], so equal means left side == right side
    for i in range(n):
        if prefixsum[i] == suffixsum[i]:
            return i
    return -1

print(findEquilibrium([1, 2, 0, 3]))              # expected 2
print(findEquilibrium([1, 1, 1, 1]))              # expected -1
print(findEquilibrium([-7, 1, 5, 2, -4, 3, 0]))   # expected 3


                

