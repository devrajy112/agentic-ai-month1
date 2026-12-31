"""Day 3 DSA - Hash maps: Valid Anagram, Group Anagrams."""


def is_anagram(s, t):
    if len(s) != len(t):
        return False
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


def group_anagrams(words):
    groups = {}
    for word in words:
        key = "".join(sorted(word))  # anagrams share the same sorted letters
        groups.setdefault(key, []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # True
    print(is_anagram("rat", "car"))          # False
    print(is_anagram("", ""))                # True
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(group_anagrams([]))                # []
