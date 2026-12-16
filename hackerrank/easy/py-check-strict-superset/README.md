# Check Strict Superset

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a set $A$ and $n$ other sets.   
Your job is to find whether set $A$ is a strict superset of each of the $N$ sets.   

Print `True`, if $A$ is a *strict superset* of each of the $N$ sets. Otherwise, print `False`. 

A strict superset has at least one element that does not exist in its subset.  

**Example**  
Set$([1, 3, 4])$ is a _strict superset_ of set$([1,3])$.  
Set$([1, 3, 4])$ is not a _strict superset_ of set$([1, 3, 4])$.   
Set$([1, 3, 4])$ is not a _strict superset_ of set$([1, 3, 5])$.  

**Input Format**

The first line contains the space separated elements of set $A$.  
The second line contains integer $n$, the number of other sets.   
The next $n$ lines contains the space separated elements of the other sets.  



**Constraints**

+ $0 < len(set(A)) < 501$   
+ $0 < N < 21 $  
+ $0 < len(otherSets) < 101$  



**Output Format**

Print `True` if set $A$ is a _strict superset_ of all other $N$ sets. Otherwise, print `False`.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-16T06:50:23.901Z  

```py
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

```

---

[View on HackerRank](https://www.hackerrank.com/challenges/py-check-strict-superset/problem)