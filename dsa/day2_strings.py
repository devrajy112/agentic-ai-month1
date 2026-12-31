"""Day 2 DSA - Strings: Valid Palindrome, Reverse String."""


def is_palindrome(s):
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    return cleaned == cleaned[::-1]


def reverse_string(chars):
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return chars


if __name__ == "__main__":
    print(is_palindrome("A man, a plan, a canal: Panama"))  # True
    print(is_palindrome("race a car"))                      # False
    print(is_palindrome(""))                                # True
    print(reverse_string(["h", "e", "l", "l", "o"]))  # ['o', 'l', 'l', 'e', 'h']
    print(reverse_string(["a"]))                      # ['a']
    print(reverse_string([]))                         # []
