# Example 1:

# Input: time = [1,2,3], totalTrips = 5
# Output: 3
# Explanation:
# - At time t = 1, the number of trips completed by each bus are [1,0,0].
#   The total number of trips completed is 1 + 0 + 0 = 1.
# - At time t = 2, the number of trips completed by each bus are [2,1,0].
#   The total number of trips completed is 2 + 1 + 0 = 3.
# - At time t = 3, the number of trips completed by each bus are [3,1,1].
#   The total number of trips completed is 3 + 1 + 1 = 5.
# So the minimum time needed for all buses to complete at least 5 trips is 3.
# Example 2:

# Input: time = [2], totalTrips = 1
# Output: 2
# Explanation:
# There is only one bus, and it will complete its first trip at t = 2.
# So the minimum time needed to complete 1 trip is 2.

def maxTimeTaken(arr, tar):
    low = min(arr)
    high = low*tar
    while low <= high:
        mid = (low+high)//2
        time_taken = 0

        for bus in arr:
            time_taken += mid//bus
        if time_taken >= tar:
            high = mid - 1
        else:
            low = mid + 1

    return low

print(maxTimeTaken([1, 2, 3], 5)) # expected 3
print(maxTimeTaken([2, 2, 3], 5)) # expected 4
print(maxTimeTaken([2], 1))       # expected 2
