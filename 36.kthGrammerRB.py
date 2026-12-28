#  779. K-th Symbol in Grammar
# We build a table of n rows (1-indexed). We start by writing 0 in the 1st row. Now in every subsequent row, we look at the previous row and replace each occurrence of 0 with 01, and each occurrence of 1 with 10.

# Example 1:

# Input: n = 1, k = 1
# Output: 0
# Explanation: row 1: 0
# Example 2:

# Input: n = 2, k = 1
# Output: 0
# Explanation:
# row 1: 0
# row 2: 01

def kthGrammar(n, k):
    if n == 1:
        return 0
    no_of_element = 2 ** (n-1)
    mid = no_of_element//2
    if (k <= mid):
        return kthGrammar(n-1, k)
    return 1-kthGrammar(n-1, k-mid)

print(kthGrammar(2, 1)) #output 0
print(kthGrammar(2, 2)) #output 1
print(kthGrammar(3, 1)) #output 0
print(kthGrammar(3, 2)) #output 1
print(kthGrammar(3, 3)) #output 1
print(kthGrammar(3, 4)) #output 0