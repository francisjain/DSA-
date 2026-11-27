
# Input: nums = [4,5,6,7,0,1,2], target = 0
# Output: 4

# Input: nums = [4,5,6,7,0,1,2], target = 3
# Output: -1

# Input: nums = [1], target = 0
# Output: -1

def rotatedSorted(arr, tar):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (low+high)//2
        if arr[mid]==tar:
            return mid
        if arr[mid] >= arr[low]:
            if arr[mid] >= tar and tar >= arr[low]:
                high = mid-1
            else:
                low = mid+1
        else:
            if arr[mid] >= tar and tar <= arr[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1
print(rotatedSorted([4,5,6,7,0,1,2],0))
print(rotatedSorted([4,5,6,7,0,1,2],2))
print(rotatedSorted([1],0))