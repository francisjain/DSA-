def checkPalindrome(s):
    # Remove spaces and convert to lowercase
    s = s.replace(" ", "").lower()
    # Check if the string is equal to its reverse
    print(s)
    print(s[::-1])
    a=""
    for i in range(len(s)-1, -1, -1):
        a += s[i]
    print(a)  #this is same as s[::-1]
    return s == s[::-1]

# print(checkPalindrome("A man a plan a canal Panama"))  # True
# print(checkPalindrome("racecar"))  # True
# print(checkPalindrome("hello"))  # False


def secondCheckPalindrome(s):
    s = s.replace(" ", "").lower()
    left = 0
    right = len(s)-1
    while left <= right:
        if s[left] == s[right]:
            left +=1
            right -=1
        else:
            return False
    return True

# print(secondCheckPalindrome("A man a plan a canal Panama"))  # True
# print(secondCheckPalindrome("racecar"))  # True
# print(secondCheckPalindrome("hello"))  # False


# in case of "A man, a plan, a canal Panama!"

def thirdway(s):
    left = 0
    right = len(s) - 1
    while left < right:
        # print(s[left].isalnum())
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1
    return True


print(thirdway("A man, a plan a canal, Panama!"))  # True
print(thirdway("r aceca,r"))  # True
print(thirdway("hello"))  # False