def separate(s):
    if s == "":
        return []

    result = []
    group = s[0]

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            group += s[i]
        else:
            result.append(group)
            group = s[i]

    result.append(group)
    return result


# Sample Output
print(separate('cartoon'))   # ['c', 'a', 'r', 't', 'oo', 'n']
print(separate('network'))   # ['n', 'e', 't', 'w', 'o', 'r', 'k']
print(separate('aabbcc'))    # ['aa', 'bb', 'cc']
print(separate('cccbbaaa'))  # ['ccc', 'bb', 'aaa']