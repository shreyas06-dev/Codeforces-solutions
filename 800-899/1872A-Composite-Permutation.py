# 1872A - A. Composite Permutation
# Rating: 800
# Approach: For n <= 3, no valid permutation exists, so print -1.
# Otherwise, use the base pattern [4, 2, 3, 1] and append 5..n.

t = int(input())
for _ in range(t):
    n = int(input())
    if n <= 3:
        print(-1)
    else:
        p = [4, 2, 3, 1] + list(range(5, n + 1))
        print(*p)