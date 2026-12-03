if __name__ == "__main__":
    n = int(input())
    records = []
    
    for _ in range(n):
        name = input()
        score = float(input())
        records.append([name,score])
        
    unique_scores_set = set()
    
    for student in records:
        student_name = student[0]
        student_score = student[1]
        unique_scores_set.add(student_score)
    
    unique_scores_list = list(unique_scores_set)
    unique_scores_list.sort()
    second_lowest = unique_scores_list[1]
    
    matching_names = []
    for student in records:
        student_name = student[0]
        student_score = student[1]
        if student_score == second_lowest:
            matching_names.append(student_name)
    
    matching_names.sort()
    
    for names in matching_names:
        print(names)
        
