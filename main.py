a = 0
def length(n):
    global a
    if len(n) == 0:
        return 0
    a += 1
    length(n[1:])

length([1, 2, 3, 4, 5])

print(a)