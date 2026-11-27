# class NumArray:

#     def __init__(self, nums: list[int]):
#         ps = [0 for i in range(len(nums))]
#         ps[0] = nums[0]
#         for i in range(1, len(ps)):
#             ps[i] = ps[i - 1] + nums[i]
#         self.prefixsum = ps
#         print(self.prefixsum)

#     def sumRange(self, left: int, right: int) -> int:
#         if left == 0:
#             return self.prefixsum[right]
#         else:
#             return self.prefixsum[right] - self.prefixsum[left - 1]

# obj =NumArray([-2,0,3,-5,2,-1])

# print(obj.sumRange(0,2))


# def findSum(arr):
#     prefixsum = [0 for i in range(len(arr))]

#     prefixsum[0] = arr[0]
#     for i in range(1,len(prefixsum)):
#         prefixsum[i]= prefixsum[i-1] + arr[i]
#     return prefixsum

# print(findSum([1,2,3,4]))
# print(findSum([1,1,1,1,1]))
# print(findSum([3,1,2,10,1]))
    