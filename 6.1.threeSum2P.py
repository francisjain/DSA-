# Example 1
# Input: nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
# Explanation:
# nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
# nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
# nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
# The distinct triplets are [-1,0,1] and [-1,-1,2].
# Notice that the order of the output and the order of the triplets does not matter.

# Example 2:
# Input: nums = [0,1,1]
# Output: []
# Explanation: The only possible triplet does not sum up to 0.

# Example 3:
# Input: nums = [0,0,0]
# Output: [[0,0,0]]
# Explanation: The only possible triplet sums up to 0.[-4,-1,-1,0,1,2]

def threeSum(arr, k):
    arr.sort()
    n = len(arr)
    result = list()

    for i in range(n-2):
        left = i+1
        right = n-1
        while left < right:
            s = arr[left]+arr[right]+arr[i]
            if s == k:
                temp=[arr[i],arr[left],arr[right]]
                if temp not in result:
                    result.append(temp)
                while left<right and arr[left]==arr[left-1]:
                    left+=1
                while left<right


print(threeSum([-1, 0, 1, 2, -1, -4], 0))  # expected [[-1,-1,2],[-1,0,1]]
print(threeSum([0, 1, 1], 0))          # expected []
print(threeSum([0, 0, 0], 0))          # expected [[0,0,0]]
