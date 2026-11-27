# Example 1:

# Input: s = "xyzzaz"
# Output: 1
# Explanation: There are 4 substrings of size 3: "xyz", "yzz", "zza", and "zaz".
# The only good substring of length 3 is "xyz".
# Example 2:

# Input: s = "aababcabc"
# Output: 4
# Explanation: There are 7 substrings of size 3: "aab", "aba", "bab", "abc", "bca", "cab", and "abc".
# The good substrings are "abc", "bca", "cab", and "abc".


def distinctThree(s):
    start = 0
    frequecy = dict()
    count = 0
    for i in range(len(s)):
        frequecy[s[i]] = frequecy.get(s[i], 0)+1

        if i - start+1 == 3:
            if len(frequecy) == 3:
                count += 1
            frequecy[s[start]] -= 1
            if frequecy[s[start]] == 0:
                del frequecy[s[start]]

            start += 1

    return count


print(distinctThree("aababcabc"))
print(distinctThree("xyzzaz"))
