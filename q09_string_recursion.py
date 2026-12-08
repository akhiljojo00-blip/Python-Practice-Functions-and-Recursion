def rev(s):
    if len(s) <= 1:
        return s
    return rev(s[1:]) + s[0]


def is_pal(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_pal(s[1:-1])


print(rev("python"))
print(is_pal("madam"))
print(is_pal("level"))
print(is_pal("hello"))