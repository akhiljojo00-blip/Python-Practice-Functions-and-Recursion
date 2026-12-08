x = 10
y = 1


def f():
    x = 5
    return x * 2


def g():
    global x
    x = x + 1


def h(n):
    n = n + 100
    return n


print(f())
print(x)
g()
print(x)
print(h(y))
print(y)