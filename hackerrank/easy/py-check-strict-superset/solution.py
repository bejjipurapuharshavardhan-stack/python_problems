set_A = set(map(int, input().split()))
n = int(input())
is_strict_super = True

for _ in range(n):
    hex = set(map(int, input().split()))
    
    for i in hex:
        if ((i not in set_A) or (len(hex) > len(set_A))):
            is_strict_super = False
            break
print(is_strict_super)
