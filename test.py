
def twosumBinary(arr, tar):

    for i in range(len(arr)-1):
        need = tar - arr[i]
        print(need)
        low = i
        high = len(arr)-1

        while low <= high:
            mid = (low + high)//2

            if arr[mid] == need:
                return [i+1, mid+1]
            elif arr[mid] < need:
                low = mid + 1
            else:
                high = mid - 1
    return -1


print(twosumBinary([2, 7, 11, 15], 9))
print(twosumBinary([3, 2, 4], 6))
print(twosumBinary([2, 4, 6, 7, 9, 10, 13, 16], 16))
