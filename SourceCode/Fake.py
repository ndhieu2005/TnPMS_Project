import os
import random

# Vietnamese name components
last_names = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý"]
middle_names = ["Văn", "Thị", "Minh", "Hữu", "Ngọc", "Thành", "Quang", "Hoàng", "Thanh", "Thu", "Trung", "Thành", "Hồng", "Thúy", "Duy", "Khánh", "Quốc"]
first_names = ["An", "Bình", "Châu", "Dũng", "Hạnh", "Hoa", "Hùng", "Huy", "Huyền", "Khoa", "Lan", "Long", "Linh", "Nam", "Ngọc", "Phương", "Quân", "Quỳnh", "Trang", "Tuấn", "Trung"]

# Vietnamese project name components
project_prefixes = ["Dự án", "Chương trình", "Hệ thống", "Ứng dụng", "Giải pháp"]
project_focus = ["Thiết kế giao diện", "Phát triển website", "Ứng dụng di động", "Tích hợp CRM", "Quản lý nhân sự", "Cổng thông tin", "Hệ thống bán hàng", "Phần mềm kế toán", "Nâng cấp cơ sở dữ liệu", "Triển khai ERP"]

# Task types and roles as before
task_types = [
    (1, 'Design'),
    (2, 'Code'),
    (3, 'Test'),
    (4, 'BA'),
    (5, 'Deploy')
]

roles = [
    (1, 'Project Manager'),
    (2, 'Developer'),
    (3, 'Tester'),
    (4, 'Designer'),
    (5, 'Business Analyst')
]

# Generate SQL
base_sql = "-- Sample data for ProjectManagement with TaskType (Vietnamese names)\n\n"

# TaskType
tasktype_sql = "\n".join([f"INSERT INTO TaskType (TaskTypeID, TypeName) VALUES ({tt[0]}, '{tt[1]}');" for tt in task_types]) + "\n\n"

# Role
role_sql = "\n".join([f"INSERT INTO Role (RoleID, RoleName, Description) VALUES ({r[0]}, '{r[1]}', '{r[1]} role');" for r in roles]) + "\n\n"

# Generate Vietnamese full name
def generate_vietnamese_name():
    return f"{random.choice(last_names)} {random.choice(middle_names)} {random.choice(first_names)}"

# Generate project name
def generate_project_name():
    return f"{random.choice(project_prefixes)} {random.choice(project_focus)}"

employee_data = []
project_data = []
task_data = []
participate_data = []
employeetask_data = []

employee_count = 1500
project_count = 100
tasks_per_project = 10
participate_per_project = 5
task_assignments_per_task = 3

# Employees
for emp_id in range(1, employee_count + 1):
    name = generate_vietnamese_name()
    position = random.choice(['Developer', 'Tester', 'Designer', 'Business Analyst', 'Project Manager'])
    if position == 'Project Manager':
        rate_val = 'NULL'
    else:
        rate_val = f"{round(random.uniform(15.0, 50.0), 2)}"
    phone = f"09{random.randint(10000000, 99999999)}"
    email = f"{name.replace(' ', '').lower()}@example.com"
    employee_data.append(
        f"INSERT INTO Employee (EmployeeID, Name, Position, Rate, Phone, Email) VALUES ({emp_id}, '{name}', '{position}', {rate_val}, '{phone}', '{email}');"
    )

# Projects
for proj_id in range(1, project_count + 1):
    name = generate_project_name()
    start_date = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    end_date = f"2026-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    description = f"Mô tả cho {name}"
    status = random.choice(['Not Started', 'In Progress', 'Completed', 'On Hold', 'Cancelled'])
    if status in ('Not Started', 'In Progress', 'On Hold', 'Cancelled'):
        end_date = 'NULL'
    project_data.append(
        f"INSERT INTO Project (ProjectID, Name, StartDate, EndDate, Description, Status) VALUES ({proj_id}, '{name}', '{start_date}', '{end_date}', '{description}', '{status}');"
    )

# Tasks
task_id_counter = 1
for proj_id in range(1, project_count + 1):
    for _ in range(tasks_per_project):
        task_name = f"Công việc {task_id_counter}"
        task_type_id = random.choice([1, 2, 3, 4, 5])
        assigned_date = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
        deadline = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
        task_data.append(
            f"INSERT INTO Task (TaskID, TaskName, TaskTypeID, AssignedDate, Deadline, ProjectID) VALUES ({task_id_counter}, '{task_name}', {task_type_id}, '{assigned_date}', '{deadline}', {proj_id});"
        )
        task_id_counter += 1

# Participate_In
for proj_id in range(1, project_count + 1):
    participants = random.sample(range(1, employee_count + 1), participate_per_project)
    for emp_id in participants:
        role_id = random.choice([1, 2, 3, 4, 5])
        participate_data.append(
            f"INSERT INTO Participate_In (EmployeeID, ProjectID, RoleID) VALUES ({emp_id}, {proj_id}, {role_id});"
        )

# EmployeeTask
task_count = task_id_counter - 1
for task_id in range(1, task_count + 1):
    assigned_employees = random.sample(range(1, employee_count + 1), task_assignments_per_task)
    for emp_id in assigned_employees:
        start_dt = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d} {random.randint(8, 10):02d}:00:00"
        end_dt = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d} {random.randint(11, 18):02d}:00:00"
        total_time = round(random.uniform(1.0, 8.0), 2)
        role_id = random.choice([1, 2, 3, 4, 5])
        employeetask_data.append(
            f"INSERT INTO EmployeeTask (EmployeeID, TaskID, Start, End, TotalTime, RoleID) VALUES ({emp_id}, {task_id}, '{start_dt}', '{end_dt}', {total_time}, {role_id});"
        )

# Combine all SQL statements
all_sql = base_sql + tasktype_sql + role_sql \
          + "\n".join(employee_data) + "\n\n" \
          + "\n".join(project_data) + "\n\n" \
          + "\n".join(task_data) + "\n\n" \
          + "\n".join(participate_data) + "\n\n" \
          + "\n".join(employeetask_data) + "\n"

# Save to file
file_path = "Data.sql"
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(all_sql)

file_size = os.path.getsize(file_path)
file_size
