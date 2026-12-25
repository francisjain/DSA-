# Input: arr[] = [1, 3, 2, 4]
# Output: [3, 4, 4, -1]
# Explanation: The next larger element to 1 is 3, 3 is 4, 2 is 4 and for 4, since it doesn't exist, it is -1.
# Input: arr[] = [6, 8, 0, 1, 3]
# Output: [8, -1, 1, 3, -1]
# Explanation: The next larger element to 6 is 8, for 8 there is no larger elements hence it is -1, for 0 it is 1

def nextGrtRhtS(arr):

    ans =[-1]*len(arr)
    s=list()

    for i in range(len(arr)-1,-1,-1):
        while len(s)!=0 and arr[i] >= s[-1]:
            s.pop()
        if len(s)!=0:
            ans[i]=s[-1]

        s.append(arr[i])

    return ans

print(nextGrtRhtS([1, 3, 2, 4]))
print(nextGrtRhtS([6, 8, 0, 1, 3]))
