# Example 1:

# Input: nums = [1,2,3]
# Output: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

def findSubset(nums,i,result,subset):
    if i== len(nums):
        result.append(subset[:])
        return
    findSubset(nums,i+1,result,subset)

    subset.append(nums[i])
    findSubset(nums,i+1,result,subset)
    subset.pop() #Backtracking - it removes the last added element likelly clearing the subset

def subsets(nums):
    result = []
    subset=[]
    findSubset(nums,0,result,subset)
    return result

print(subsets([1, 2, 3]))


# def subsets(nums):
#     result = []
#     def backtrack(start, current):
#         result.append(current[:])
#         for i in range(start, len(nums)):
#             current.append(nums[i])
#             backtrack(i + 1, current)
#             current.pop()
#     backtrack(0, [])
#     return result
