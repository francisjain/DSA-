# Input:  arr[] = [2, 3, 7, 10, 11, 11, 25], target = 9
# Output: 3
# Explanation: 3 is the smallest index in arr[] where element (arr[3] = 10) is greater than or equal to 9.
# Input: arr[] = [2, 3, 7, 10, 11, 11, 25], target = 11
# Output: 4
# Explanation: 4 is the smallest index in arr[] where element (arr[4] = 11) is greater than or equal to 11.
# Input: arr[] = [2, 3, 7, 10, 11, 11, 25], target = 100
# Output: 7
# Explanation: As no element in arr[] is greater than 100, return the length of array.
def lowBound(arr,tar):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]>=tar:
            high = mid-1
        elif arr[mid]<tar:
            low=mid+1
    return low

print(lowBound([2, 3, 7, 10, 11, 11, 25],9))
print(lowBound([2, 3, 7, 10, 11, 11, 25],11))
print(lowBound([2, 3, 7, 10, 11, 11, 25],100))
