emp_names = ["Harini", "Sri","Sahana"]
salary = [ 45000, 30000, 50000]

max_salary = salary[0]
max_index = 0

i = 1

while i < len(salary):
    if salary[i] > max_salary:
        max_salary = salary[i]
        max_index = i

    i = i + 1
print(emp_names[max_index])