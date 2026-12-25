
def twosumBinary(arr, tar):

    start = 0
    max_a=0
    win_s =0

    for i in range(len(arr)):
        max_a+=arr[i]
        if i -start+1 == tar:
            win_s = max(max_a,win_s)
            max_a -= arr[start]
            start+=1
    return win_s
    


print(twosumBinary([2, 7, 11, 15],2))
print(twosumBinary([3, 2, 4],1))
print(twosumBinary([2, 4, 6, 7, 9, 10, 13, 16], 2))
