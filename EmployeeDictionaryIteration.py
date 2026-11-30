# Iterate over employee fields and field values.
employee_dict = {
    "emp_id": 1,
    "emp_name": "Ram",
    "emp_salary": 50000,
    "emp_exp": 5,
}

for employee_key in employee_dict:
    # Loop directly through the dictionary to print each field name.
    print(employee_key)

for employee_value in employee_dict.values():
    # values() allows iteration through only the employee data.
    print(employee_value)
