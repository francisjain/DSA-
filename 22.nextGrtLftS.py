# Input: arr[] = [10, 4, 2, 20, 40, 12, 30]
# Output: [-1, 10, 4, -1, -1, 40, 40]
# Explanation:
# For 10, no elements on the left, so answer is -1.
# For 4, previous greater element is 10.
# For 2, previous greater element is 4.
# For 20, no element on the left greater than 20, so answer is -1.
# For 40, no element on the left greater than 40, so answer is -1.
# For 12, previous greater element is 40.
# For 30, previous greater element is 40.

def nextGrtLftS(arr):
    ans = [-1] * len(arr)
    s=list()
    for i in range(len(arr)):
        while len(s)!=0 and arr[i]>s[-1]:
            s.pop()
        if len(s)!=0:
            ans[i]=s[-1]
        s.append(arr[i])

    return ans

print(nextGrtLftS([10, 4, 2, 20, 40, 12, 30])) #output: [-1, 10, 4, -1, -1, 40, 40]
print(nextGrtLftS([1, 3, 2, 4])) #output: [-1, -1, 3, -1]
print(nextGrtLftS([6, 8, 0, 1, 3])) #output: [-1, -1, 8, 8, 8]