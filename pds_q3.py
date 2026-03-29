def moveDups(s):
    seen = ""
    front = ""
    duplicates = ""

    for ch in s:
        if ch not in seen:
            seen += ch
            front += ch
        else:
            duplicates += ch

    if duplicates == "":
        return front
    else:
        return front + "_" + duplicates


# Sample Output
print(moveDups('cartoon'))   # carton_o
print(moveDups('network'))   # network
print(moveDups('aabbcc'))    # abc_abc
print(moveDups('cccbbaaa'))  # cba_ccbaa