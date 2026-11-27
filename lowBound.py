def lowBound(arr: list(), target):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (low+high)//2
        
        if arr[mid] >= target:
            high = mid - 1
            print("high", high)
        elif arr[mid] < target:
            low = mid + 1
            print("low", low)

    return low

print(lowBound([2, 3, 7, 10, 11,11,11, 25], 11)) # Output: 4
