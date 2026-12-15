num_a = int(input().strip())
raw_a = input().split()
set_a = set()

idx = 0
while idx < num_a and idx < len(raw_a):
    set_a.add(int(raw_a[idx]))
    idx += 1

num_ops = int(input().strip())

for _ in range(num_ops):
    op_line = input().split()
    if len(op_line) == 0:
        continue

    op_name = op_line[0]
    raw_other = input().split()
    other_set = set()

    for token in raw_other:
        other_set.add(int(token))

    if op_name == "update":
        set_a.update(other_set)
    elif op_name == "intersection_update":
        set_a.intersection_update(other_set)
    elif op_name == "difference_update":
        set_a.difference_update(other_set)
    elif op_name == "symmetric_difference_update":
        set_a.symmetric_difference_update(other_set)

total = 0
for element in set_a:
    total += element

print(total)
