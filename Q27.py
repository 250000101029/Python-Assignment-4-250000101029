def greatest(a, b, c):
    if a >= b and a >= c:
        return a
    return b if b >= c else c

print(greatest(10, 25, 15))
