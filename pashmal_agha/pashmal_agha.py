from decimal import Decimal

n, k, p = input().split()
earn = int(n) * Decimal(k) * int(p)
print(int(earn))
