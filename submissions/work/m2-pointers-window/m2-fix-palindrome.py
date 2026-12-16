def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


print(is_palindrome("Racecar"))
print(is_palindrome("Hello"))

