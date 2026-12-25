# Input: arr[] = [1, 5, 0, 3, 4, 5]
# Output: [-1, 1, -1, 0, 3, 4]
# Explanation:
# For 1, no element on the left, so answer is -1.
# For 5, previous smaller element is 1.
# For 0, no element on the left smaller than 0, so answer is -1.
# For 3, previous smaller element is 0.
# For 4, previous smaller element is 3.
# For 5, previous smaller element is 4.

def nextLessLftS(arr):
    ans=[-1]*len(arr)
    s=list()
    for i in range(len(arr)):
        while len(s)!=0 and arr[i] <=s[-1]:
            s.pop()
        if len(s)!=0:
            ans[i]=s[-1]
        s.append(arr[i])

    return ans

print(nextLessLftS([1, 5, 0, 3, 4, 5])) #output: [-1, 1, -1, 0, 3, 4]
print(nextLessLftS([4, 8, 5, 2, 25])) #output: [-1, 4, 4, -1, 2]
print(nextLessLftS([1, 3, 2, 4])) #output: [-1, 1, 1, 2]
print(nextLessLftS([6, 8, 0, 1, 3])) #output: [-1, 6, -1, 0, 1]