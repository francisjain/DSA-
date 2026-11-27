# Input: s = "ababcbacadefegdehijhklij"
# Output: [9,7,8]
# Explanation:
# The partition is "ababcbaca", "defegde", "hijhklij".

def partitionLabels(s):
    occurence = dict()
    for i in range(len(s)):
        occurence[s[i]] = i
    # print(occurence)

    p_start = 0
    p_stop = 0
    result = list()

    for i in range(len(s)):
        p_index = occurence[s[i]]
        p_stop = max(p_index, p_stop)
        if i == p_stop:
            result.append(p_stop-p_start+1)
            print(s[p_start:p_stop+1])
            p_start = i+1
    return result


print(partitionLabels("ababcbacadefegdehijhklij"))
print(partitionLabels("eccbbbbdec"))
print(partitionLabels("ababcbacadefegdehijhklijeccbbbbdec"))
