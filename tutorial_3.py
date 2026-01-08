# names = ["Alice", "Bob", "Charlie", "David", "Eve"]
# gpas = [3.9, 3.2, 3.6, 3.7, 3.5]
# hours = [10, 100, 60, 20, 40]
# names = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta", "Eta"]
# gpas = [3.8, 3.8, 3.2, 3.5, 3.4, 4.0, 3.5]
# hours = [10, 50, 100, 60, 80, 5, 55]
# elg_s=[]
# for name, gpa, volunteering in zip(names, gpas, hours):
#     is_eligible=False
#     if gpa>=3.8:
#         is_eligible=True
#     elif gpa>=3.5 and volunteering>50:
#         is_eligible=True
#     if is_eligible:
#         elg_s.append((name, gpa, volunteering))
# elg_s.sort(key=lambda each_student: (-each_student[1], -each_student[2]))
# resulting_list= [f"{n}: {g} / {v}h" for n, g, v in elg_s]
# print(resulting_list)

# my_result_list=[]
# for each_student_info in enumerate(elg_s):

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
gpas = [3.9, 3.2, 3.6, 3.7, 3.5]
hours = [10, 100, 60, 20, 40]
combined=zip(names, gpas, hours)
filtered=list(filter(lambda student: student[1] >= 3.8 or (student[1] > 3.5 and student[2] > 50), combined))
print(filtered)
filtered.sort(key=lambda each_student: (-each_student[1], -each_student[2]))
resulting_list= [f"{n}: {g} / {v}h" for n, g, v in filtered]
print(resulting_list)


    