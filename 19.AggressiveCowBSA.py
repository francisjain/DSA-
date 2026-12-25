# Input: arr[] = [1, 2, 4, 8, 9], k = 3
# Output: 3
# Explanation: The first cow can be placed at arr[0], the second at arr[2], and the third at arr[3]. The minimum distance between any two cows is 3 (between arr[0] and arr[2]), which is the maximum possible among all valid arrangements.
# Input: arr[] = [10, 1, 2, 7, 5], k = 3
# Output: 4
# Explanation: The first cow can be placed at arr[0], the second at arr[1], and the third at arr[4]. In this arrangement, the minimum distance between any two cows is 4 (between arr[1] and arr[4]), which is the maximum possible among all valid arrangements.


def findMinMaxDis(arr, k):
    arr.sort()
    low = 1
    high = arr[-1]-arr[0]
    while low <= high:
        mid = (low+high)//2
        position = arr[0]
        count = 1
        for i in range(1, len(arr)):
            if arr[i]-position >= mid:
                count += 1
                position = arr[i]

        if count >= k:
            low = mid+1
        else:
            high = mid-1
    return high


print(findMinMaxDis([1, 2, 4, 8, 9], 3))  # expected 3
print(findMinMaxDis([10, 1, 2, 7, 5], 3))  # expected 4
