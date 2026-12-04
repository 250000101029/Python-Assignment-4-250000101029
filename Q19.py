def is_pal(s):
    s = s.lower()
    return s == s[::-1]

print(is_pal("Madam"), is_pal("Hello"))
