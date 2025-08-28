# a) Convert two lists into a dictionary
keys = ["name", "age", "city"]
values = ["Alice", 25, "New York"]
dict_a = dict(zip(keys, values))
print("a)", dict_a)

# b) Merge two Python dictionaries into one
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
print("b)", merged)

# c) Print the value of key ‘history’ from the below dict
sample_dict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print("c)", sample_dict["class"]["student"]["marks"]["history"])

# d) Initialize dictionary with default values
employees = ["Kelly", "Emma", "John"]
defaults = {"designation": "Developer", "salary": 8000}
dict_d = dict.fromkeys(employees, defaults)
print("d)", dict_d)

# e) Create a dictionary by extracting the keys from a given dictionary
sample_dict2 = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}
keys_to_extract = ["name", "salary"]
new_dict = {k: sample_dict2[k] for k in keys_to_extract}
print("e)", new_dict)

# f) Delete a list of keys from a dictionary
sample_dict3 = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}
keys_to_remove = ["name", "salary"]
for key in keys_to_remove:
    sample_dict3.pop(key, None)
print("f)", sample_dict3)

# g) Check if a value exists in a dictionary
sample_dict4 = {"a": 1, "b": 2, "c": 3}
print("g)", 2 in sample_dict4.values())

# h) Rename key of a dictionary
sample_dict5 = {"name": "Kelly", "age": 25}
sample_dict5["first_name"] = sample_dict5.pop("name")
print("h)", sample_dict5)

# i) Get the key of a minimum value from the following dictionary
sample_dict6 = {"Physics": 82, "Math": 65, "History": 75}
min_key = min(sample_dict6, key=sample_dict6.get)
print("i)", min_key)

# j) Change value of a key in a nested dictionary
sample_dict7 = {"emp1": {"name": "Jhon", "salary": 7500},
                "emp2": {"name": "Emma", "salary": 8000},
                "emp3": {"name": "Brad", "salary": 6500}}
sample_dict7["emp3"]["salary"] = 8500
print("j)", sample_dict7)

2.
text = "Python is great. Python is easy to learn."
char_count = {}

for char in text:
    if char != " ":  # ignore spaces
        char_count[char] = char_count.get(char, 0) + 1

print("2)", char_count)
3.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

N = 20
primes = [i for i in range(2, N) if is_prime(i)]

prime_dict = {i+1: primes[i] for i in range(len(primes))}
print("3)", prime_dict)


def group_by_department(employees):
    dept_employees = {}

    for emp_id, info in employees.items():
        dept = info["department"]
        # Nếu chưa có phòng ban trong dict thì khởi tạo
        if dept not in dept_employees:
            dept_employees[dept] = {}
        # Thêm nhân viên vào phòng ban đó (chỉ giữ name và salary)
        dept_employees[dept][emp_id] = {
            "name": info["name"],
            "salary": info["salary"]
        }

    return dept_employees


# Ví dụ dữ liệu đầu vào
employees = {
    1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
    1002: {"name": "Bob", "department": "Sales", "salary": 50000},
    1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
    1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
    1005: {"name": "Eve", "department": "Sales", "salary": 55000},
}

dept_employees = group_by_department(employees)

# In kết quả
print(dept_employees)