# 2145A - Candies for Nephews
# Rating: 800
# Approach: We need to add the minimum number of candies so the total
# is divisible by 3 (for the three nephews). If n % 3 == 0, we need 0.
# Otherwise, we need 3 - (n % 3) candies to reach the next multiple of 3.

t = int(input())

for _ in range(t):
    n = int(input())
    rem = n % 3
    if rem == 0:
        print(0)
    else:
        print(3 - rem)