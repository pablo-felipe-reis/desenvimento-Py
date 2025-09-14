def Fatorial(n):
    if (n == 1) or (n == 0):
        return 1
    else:
        return n * Fatorial(n - 1)