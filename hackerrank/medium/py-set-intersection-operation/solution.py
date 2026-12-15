n = int(input())
elements_a = input().split()
my_set1 = set()
count = 0
while(count < n) and count < len(elements_a):
    item = int(elements_a[count])
    my_set1.add(item)
    count+=1
    
m = int(input())
elements_b = input().split()
my_set2 = set()
count = 0
while(count < m) and count < len(elements_b):
    item = int(elements_b[count])
    my_set2.add(item)
    count+=1

result = my_set1.intersection(my_set2)
print(len(result))
