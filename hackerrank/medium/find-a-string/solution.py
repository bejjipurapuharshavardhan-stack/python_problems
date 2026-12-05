def count_substring(string, sub_string):
    tot = 0
    #slide a window of size len(target) across the string
    for i in range(len(string)-len(sub_string)+1):
        part = string[i : i+len(sub_string)]
        if part == sub_string:
            tot += 1
    return tot
            
