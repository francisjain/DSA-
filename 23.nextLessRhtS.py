# Input: arr[] = [4, 8, 5, 2, 25]
# Output: [2, 5, 2, -1, -1]
# Explanation: 
# The first element smaller than 4 having index > 0 is 2.
# The first element smaller than 8 having index > 1 is 5.
# The first element smaller than 5 having index > 2 is 2.
# There are no elements smaller than 4 having index > 3.
# There are no elements smaller than 4 having index > 4.

def nextLessRhtS(arr):
    ans = [-1 for i in range(len(arr))]
    s=list()
    for i in range(len(arr)-1,-1,-1):
        while len(s)!=0 and arr[i] <= s[-1]:
            s.pop()
        if len(s)!=0:
            ans[i]=s[-1]
        s.append(arr[i])
    return ans

print(nextLessRhtS([4, 8, 5, 2, 25])) #output: [2, 5, 2, -1, -1]
print(nextLessRhtS([1, 3, 2, 4])) #output: [-1, 2, -1, -1]
print(nextLessRhtS([6, 8, 0, 1, 3])) #output: [0, 0, -1, -1, -1]