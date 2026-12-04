def largest(l):
    m = l[0]
    for x in l:
        if x > m:
            m = x
    return m

print(largest([3, 8, 2, 9, 4]))
