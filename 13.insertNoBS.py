
# Input: nums = [1,3,5,6], target = 5
# Output: 2 

# Input: nums = [1,3,5,6], target = 2
# Output: 1 

# Input: nums = [1,3,5,6], target = 7
# Output: 4

def insertNumber(arr,tar):
    low=0
    high=len(arr)-1
    while low<=high:
        mid = (low+high)//2
        if arr[mid]==tar:
            return mid
        if arr[mid]<tar:
            low=mid+1
        else:
            high=mid-1
    return low

print(insertNumber([1,3,5,6],5))
print(insertNumber([1,3,5,6],2))
print(insertNumber([1,3,5,6],7))
