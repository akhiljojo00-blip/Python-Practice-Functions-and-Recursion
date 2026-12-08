calls = 0


def fib(n):
    global calls
    calls += 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


first_8 = []
for i in range(8):
    first_8.append(fib(i))
print(first_8)

calls = 0
result = fib(4)
print(f"fib(4) = {result} using {calls} calls")