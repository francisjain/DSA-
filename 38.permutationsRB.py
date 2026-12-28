# 46. Permutations
# Input: nums = [1,2,3]
# Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

def findPermutations(nums, l, r, result):
    if l==r:
        result.append(nums[:])
        return
    for i in range(l,r+1):
        nums[i],nums[l]=nums[l],nums[i]
        findPermutations(nums, l+1, r, result)
        nums[i],nums[l]=nums[l],nums[i]

def permute(nums):
    result=[]
    findPermutations(nums,0,len(nums)-1,result)
    return result     

print(permute([1, 2, 3]))