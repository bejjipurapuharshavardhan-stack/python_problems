test_cases =int(input())

for _ in range(test_cases):
    num_A = int(input())
    A = set(map(int, input().split()))
    
    num_B = int(input())
    B = set(map(int, input().split()))
    
    print(A.issubset(B))
