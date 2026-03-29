def change(s):
    count = {}

    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    max_count = 0
    for value in count.values():
        if value > max_count:
            max_count = value

    return len(s) - max_count


# Sample Output
print(change('R'))        # 0
print(change('RGRGR'))    # 2
print(change('GRG'))      # 1