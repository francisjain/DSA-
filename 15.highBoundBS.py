def highBound(arr,tar):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]<=tar:
            low=mid+1
        elif arr[mid]>tar:
            high=mid-1
    return low


print(highBound([2, 3, 7, 10, 11, 11, 25],9))
print(highBound([2, 3, 7, 10, 11, 11,11, 25],11))
print(highBound([2, 3, 7, 10, 11, 11, 25],100))