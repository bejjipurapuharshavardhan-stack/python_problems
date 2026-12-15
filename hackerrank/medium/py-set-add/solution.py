n = int(input())
count = 0
my_set = set()

while(count < n):
    countries = input()
    my_set.add(countries)
    count+=1

print(len(my_set))
