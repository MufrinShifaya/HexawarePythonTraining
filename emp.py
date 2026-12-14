employee_ids = [101, 102, 103, 104, 105]

search_id = int(input("Enter employee ID: "))

for emp in employee_ids:
    if emp == search_id:
        print("Employee ID found")
        break
else:
    print("Employee ID not found")