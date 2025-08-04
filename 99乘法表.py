a = 1
while a <= 9:
    b = 1
    while b <= a:
        print('%dX%d=%d\t' % (b, a, a*b),end="")
        b = b + 1
    print()
    a = a + 1