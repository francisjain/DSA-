# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation:
# The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Explanation:
# The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.


def twoPointer(arr,target):
    left =0 
    right=len(arr)-1

    while left < right:
        
        if arr[left]+arr[right] == target:
            return [left+1,right+1]
        
        if arr[left]+arr[right]  > target :
            right -=1
        else:
            left +=1        
        
    return -1

print(twoPointer([2,7,11,15],9))
print(twoPointer([2,3,4],6))
print(twoPointer([2,4,6,7,9,10,13,16],16))

