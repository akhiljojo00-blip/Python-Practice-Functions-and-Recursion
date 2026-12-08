def bs(lst, target, lo, hi):
    if lo > hi:
        return -1

    mid = (lo + hi) // 2
    print(f"checking index {mid} value {lst[mid]}")

    if lst[mid] == target:
        return mid
    elif target < lst[mid]:
        return bs(lst, target, lo, mid - 1)
    else:
        return bs(lst, target, mid + 1, hi)


L = [5, 12, 18, 23, 34, 47, 56, 71]
print(bs(L, 47, 0, 7))
print(bs(L, 20, 0, 7))