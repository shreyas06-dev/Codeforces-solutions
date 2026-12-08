t=int(input())
# 1896A - Jagged Swaps
# Rating: 800
# Approach: the important observation is really simple in this one, in order to sort we start from index 1, but the problem is that index 0 never gets touched so we see if index 1 is value 1 or not and this leads to the solution of just checking if index 0 is 1 or not

for _ in range(t):
    
    n=int(input())
    
    a=list(map(int, input().split()))
    
    if a[0]!=1:
        print("NO")
    else:
        print("YES")