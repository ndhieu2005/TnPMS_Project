import mysql.connector
from mysql.connector import errorcode

def get_db_conn():
    #Trả về kết nối đến cơ sở dữ liệu
    return mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='2005',
        database='projectManagement',
        port = 3306
    )
# ===================== Project-related functions ====================
def add_project(name, start_date, description, status):
    """
    Thêm mới project, gọi stored procedure sp_AddProject.
    """
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [name, start_date, description, status, 0]
        result_args = cursor.callproc('sp_AddProject', args)
        new_project_id = result_args[-1]
        conn.commit()
        return new_project_id
    finally:
        cursor.close()
        conn.close()

def get_project_by_id(project_id):
    """
    Lấy thông tin project theo ID, gọi stored procedure sp_GetProjectByID.
    """
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetProjectByID', [project_id])
        for result in cursor.stored_results():
            rec =  result.fetchall()
            return rec
    finally:
        cursor.close()
        conn.close()

def update_project(project_id, name = None, start_date = None, end_date = None,description = None, status = None):

    #Gọi stored procedure sp_UpdateProjectUpdateProject để cập nhật thông tin dự án
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [
            project_id,
            name,
            start_date,
            end_date,
            description,
            status
        ]        
        cursor.callproc('sp_UpdateProject', args)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def get_employees_by_project(project_id):
    #Gọi stored procedure sp_GetEmployeesByProject để lấy danh sách nhân viên theo project.
    #Trả về list of tuples (EmployeeID, Name, Position, Phone, Email, RoleID).
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesByProject', [project_id])
        for result in cursor.stored_results():
            return result.fetchall()
    finally:
        cursor.close()
        conn.close()

def add_employee_to_project(project_id, employee_id, role_id):
    
    #Gọi stored procedure sp_AddEmployeeToProject để thêm nhân viên vào project.
    
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_AddEmployeeToProject', [project_id, employee_id, role_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def remove_employee_from_project(project_id, employee_id):
    
    #Gọi stored procedure sp_DeleteEmployeeTo_Project để xóa nhân viên khỏi project.
    
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_DeleteEmployeeTo_Project', [project_id, employee_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def update_employee_role(project_id, employee_id, new_role_id):
    
    #Gọi stored procedure sp_UpdateEmployeeRoleInProject để cập nhật role.
    
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_UpdateEmployeeRoleInProject', [project_id, employee_id, new_role_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

# =============================== Task-related functions ====================
def add_task(task_name, task_type_id, assigned_date, deadline, project_id):
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [task_name, task_type_id, assigned_date, deadline, project_id, 0]
        cursor.callproc('sp_AddTask', args)
        # Cách 1: Dùng biến OUT param (nên dùng)
        cursor.execute("SELECT @_sp_AddTask_5")
        task_id = cursor.fetchone()[0]
        if not task_id:
            # Cách 2: fallback nếu OUT param bị None
            cursor.execute("SELECT LAST_INSERT_ID()")
            task_id = cursor.fetchone()[0]
        conn.commit()
        return task_id
    finally:
        cursor.close()
        conn.close()


def add_employee_to_task(task_id, employee_id,role_id):
    #Thêm nhân viên vào task, gọi sp_AddEmployeeToTask
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_AddEmployeeToTask', [task_id, employee_id,role_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def update_employee_task_enddate(task_id, employee_id, end_datetime):
    #Cập nhật ngày kết thúc của task cho nhân viên, gọi sp_UpdateEmployeeTaskEndDate
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_UpdateEmployeeTaskEndDate', [task_id, employee_id, end_datetime])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def update_task_deadline(task_id, new_deadline):
    #Cập nhật deadline cho task, gọi sp_UpdateTaskDeadline.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_UpdateTaskDeadline', [task_id, new_deadline])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def get_task_by_id(task_id):
    #Lấy thông tin task theo ID, gọi sp_GetTaskByID
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetTaskByID', [task_id])
        for result in cursor.stored_results():
            return result.fetchall()
    finally:
        cursor.close()
        conn.close()
def delete_task(task_id):
    #Xóa task theo ID, gọi sp_DeleteTask
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_DeleteTask', [task_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def show_roles():
    #Lấy danh sách Role, gọi sp_ShowRoleID.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_ShowRoleID', [])
        roles = []
        for result in cursor.stored_results():
            roles = result.fetchall()
            break
        return roles
    finally:
        cursor.close()
        conn.close()

def add_role(role_name, description):
    #Thêm mới Role, gọi sp_AddRole.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [role_name, description, 0]
        cursor.callproc('sp_AddRole', args)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def show_tasktypes():
    #Lấy danh sách TaskType, gọi sp_ShowTaskType.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_ShowTaskType', [])
        tasktypes = []
        for result in cursor.stored_results():
            tasktypes = result.fetchall()
            break
        return tasktypes
    finally:
        cursor.close()
        conn.close()

def add_tasktype(type_name, description):
    #Thêm mới TaskType, gọi sp_AddTaskType.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [type_name, description, 0]
        cursor.callproc('sp_AddTaskType', args)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def get_tasks_by_project(project_id):
    #Lấy danh sách task theo project, gọi sp_GetTasksByProject.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetTasksByProject', [project_id])
        tasks = []
        for result in cursor.stored_results():
            tasks = result.fetchall()
            break
        return tasks
    finally:
        cursor.close()
        conn.close()

# ========================== Employee-related functions ================================

def add_employee(name, position, phone, email, rate=None):
    #Thêm mới nhân viên, gọi sp_AddEmployee và trả về EmployeeID
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [name, position, rate, phone, email, 0]
        cursor.callproc('sp_AddEmployee', args)
        conn.commit()
        return args[-1]
    finally:
        cursor.close()
        conn.close()

def delete_employee(employee_id):
    #Xóa nhân viên, gọi sp_DeleteEmployee.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_DeleteEmployee', [employee_id])
        conn.commit()
    finally:
        cursor.close()
        conn.close()
  
def get_employee_by_id(employee_id):
    #Lấy thông tin nhân viên theo ID, gọi sp_GetEmployeeByID.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeeByID', [employee_id])
        rec = None
        for result in cursor.stored_results():
            rec = result.fetchone()
            break
        return rec
    finally:
        cursor.close()
        conn.close()

def get_employees_with_no_tasks():
    #Lấy danh sách nhân viên không có task, gọi sp_GetEmployeesWithNoTasks.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesWithNoTasks', [])
        rows = []
        for result in cursor.stored_results():
            rows = result.fetchall()
            break
        return rows
    finally:
        cursor.close()
        conn.close()

def get_employees_with_no_projects():
    #Lấy danh sách nhân viên không tham gia dự án, gọi sp_GetEmployeesWithNoProjects.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesWithNoProjects', [])
        rows = []
        for result in cursor.stored_results():
            rows = result.fetchall()
            break
        return rows
    finally:
        cursor.close()
        conn.close()
def get_employees_by_task_count(min_count):
    #Lấy nhân viên có số lượng task > min_count, gọi sp_GetEmployeesByTaskCount.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesByTaskCount', [min_count])
        rows = []
        for result in cursor.stored_results():
            rows = result.fetchall()
            break
        return rows
    finally:
        cursor.close()
        conn.close()

def get_employees_by_project_count(min_count):
    #Lấy nhân viên tham gia dự án > min_count, gọi sp_GêtmployeeByProjectCount
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesByProjectCount', [min_count])
        rows = []
        for result in cursor.stored_results():
            rows = result.fetchall()
            break
        return rows
    finally:
        cursor.close()
        conn.close()

def get_employees_by_role(role_id):
    #Lấy nhân viên đã từng đảm nhận role, gọi sp_GetEmployeesByRole.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetEmployeesByRole', [role_id])
        rows = []
        for result in cursor.stored_results():
            rows = result.fetchall()
            break
        return rows
    finally:
        cursor.close()
        conn.close()


def update_employee(employee_id, name=None, position=None, phone=None, email=None, rate=None):
    #Cập nhật thông tin nhân viên, gọi sp_UpdateEmployee với các param None giữ nguyên.
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        args = [employee_id, name, position, phone, email, rate]
        cursor.callproc('sp_UpdateEmployee', args)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

#======================= OverView =============================
def get_project_overview(threshold, num_months):
    #Lấy project overview cho num_months gần đây với ngưỡng days để cảnh báo.\"\"\"
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        # Gọi procedure sp_GetProjectOverview(IN p_DaysThreshold, IN p_NumMonths)
        cursor.callproc('sp_GetProjectOverview', [threshold, num_months])
        data = []
        for result in cursor.stored_results():
            data = result.fetchall()
            break
        return data
    finally:
        cursor.close()
        conn.close()

def get_labor_cost_by_project(project_id):
    #Lấy chi tiết cost của từng task và tổng cost của project.\"\"\"
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetLaborCostByProject', [project_id])
        tasks = []
        total = 0
        for idx, result in enumerate(cursor.stored_results()):
            rows = result.fetchall()
            if idx == 0:
                tasks = rows
            else:
                # Giả sử total cost ở hàng đầu tiên cột đầu
                total = rows[0][0] if rows and rows[0] else 0
        return tasks, total
    finally:
        cursor.close()
        conn.close()

def get_labor_cost_by_period(from_date, to_date, group_by):
    #Lấy chi phí nhân công nhóm theo MONTH/QUARTER/YEAR trong khoảng from_date..to_date.\"\"\"
    conn = get_db_conn()
    try:
        cursor = conn.cursor()
        cursor.callproc('sp_GetLaborCostByPeriod', [from_date, to_date, group_by])
        data = []
        for result in cursor.stored_results():
            data = result.fetchall()
            break
        return data
    finally:
        cursor.close()
        conn.close()
