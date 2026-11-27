# Example 1:

# Input: nums = [-1,0,3,5,9,12], target = 9
# Output: 4
# Explanation: 9 exists in nums and its index is 4
# Example 2:

# Input: nums = [-1,0,3,5,9,12], target = 2
# Output: -1
# Explanation: 2 does not exist in nums so return -1


def binarySearch(arr,tar):
    low=0
    high=len(arr)-1
    while low<=high:
        mid = (low+high)//2
        if arr[mid]==tar:
            return mid
        if arr[mid]<tar:
            low = mid+1
        else:
            high= mid-1
    return -1

print(binarySearch([-1,0,3,5,9,12],9))
print(binarySearch([-1,0,3,5,9,12],2))
print(binarySearch([-1,0,3,5,9,12],5))
