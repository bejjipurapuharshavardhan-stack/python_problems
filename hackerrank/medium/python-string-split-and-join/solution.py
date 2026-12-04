

def split_and_join(line):
    res1 = line.split(" ")
    res2 = "-".join(res1)
    return res2
    
    

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
