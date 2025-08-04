import tkinter as tk
from tkinter import ttk, messagebox
import backend

class TaskPage(ttk.Frame):
    """
    TaskPage là frame quản lý các chức năng liên quan đến Task:
    - Thêm mới Task
    - Phân công nhân viên vào Task
    - Cập nhật Task
    - Thêm Role
    - Thêm TaskType
    - Tìm kiếm Task theo ProjectID
    """
    def __init__(self, parent, controller, main_menu_class):
        super().__init__(parent)
        self.controller = controller
        self.main_menu_class = main_menu_class
        # Tiêu đề chung cho Module Task
        ttk.Label(self, text="Task Module", font=('Helvetica', 16)).pack(pady=10)
        ttk.Button(self, text="Back", command=lambda: controller.show_frame(main_menu_class)).pack(pady=5)
        # Tạo Notebook chia 6 tab chức năng
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # ===== Tab 1: Add Task =====
        self.tab_add = ttk.Frame(notebook)
        notebook.add(self.tab_add, text="Add Task")
        self.build_add_tab(self.tab_add)

        # ===== Tab 2: Assign Task =====
        self.tab_assign = ttk.Frame(notebook)
        notebook.add(self.tab_assign, text="Assign Employee")
        self.build_assign_tab(self.tab_assign)

        # ===== Tab 3: Update Task =====
        self.tab_update = ttk.Frame(notebook)
        notebook.add(self.tab_update, text="Update Task")
        self.build_update_task(self.tab_update)

        # ===== Tab 4: Add Role =====
        self.tab_role = ttk.Frame(notebook)
        notebook.add(self.tab_role, text="Add Role")
        self.build_role_tab(self.tab_role)

        # ===== Tab 5: Add TaskType =====
        self.tab_type = ttk.Frame(notebook)
        notebook.add(self.tab_type, text="Add Task Type")
        self.build_type_tab(self.tab_type)

        # ===== Tab 6: Search Tasks By ProjectID =====
        self.tab_search = ttk.Frame(notebook)
        notebook.add(self.tab_search, text="Search Tasks")
        self.build_search_tab(self.tab_search)

    # --- Build Add Task Tab ---
    def build_add_tab(self, frame):
        """
        Xây dựng giao diện thêm Task mới.
        """
        # Danh sách các trường, * là bắt buộc
        labels = ['TaskName*', 'TaskTypeID*', 'AssignedDate*', 'Deadline*', 'ProjectID*']
        self.add_entries = {}

        # Tạo label + entry cho mỗi trường
        for i, lbl in enumerate(labels):
            ttk.Label(frame, text=lbl).grid(row=i, column=0, sticky='e', padx=5, pady=5)
            e = ttk.Entry(frame, width=30)
            e.grid(row=i, column=1, padx=5, pady=5)
            self.add_entries[lbl] = e

        # Nút Submit gọi hàm thêm task
        ttk.Button(frame, text="Submit", command=self.submit_add).grid(row=len(labels), column=0, columnspan=2, pady=10)

    def submit_add(self):
        """
        Xử lý sự kiện thêm Task mới.
        """
        # Đọc giá trị người dùng nhập
        vals = {lbl: e.get() for lbl, e in self.add_entries.items()}
        # Validate bắt buộc
        for req in ['TaskName*', 'TaskTypeID*', 'AssignedDate*', 'Deadline*', 'ProjectID*']:
            if not vals[req]:
                messagebox.showerror("Error", f"{req} là bắt buộc!")
                return
        try:
            new_id = backend.add_task(
                vals['TaskName*'], int(vals['TaskTypeID*']),
                vals['AssignedDate*'], vals['Deadline*'],
                int(vals['ProjectID*'])
            )
            messagebox.showinfo("Thành công", f"Task ID {new_id} đã được tạo!")
            for e in self.add_entries.values():
                e.delete(0, tk.END)
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể thêm task: {ex}")

    # --- Build Assign Task Tab ---
    def build_assign_tab(self, frame):
        """
        Xây dựng giao diện phân công nhân viên vào Task.
        """
        ttk.Label(frame, text="Task ID*").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.asg_task = ttk.Entry(frame, width=10)
        self.asg_task.grid(row=0, column=1)
        ttk.Label(frame, text="Employee ID*").grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.asg_emp = ttk.Entry(frame, width=10)
        self.asg_emp.grid(row=1, column=1)
        ttk.Label(frame, text="Role ID*").grid(row=2, column=0, sticky='e', padx=5, pady=5)
        self.asg_role = ttk.Entry(frame, width=10)
        self.asg_role.grid(row=2, column=1)

        ttk.Button(frame, text="Assign", command=self.submit_assign).grid(row=3, column=0, columnspan=2, pady=10)

    def submit_assign(self):
        """
        Xử lý sự kiện phân công nhân viên vào Task.
        """
        try:
            tid = int(self.asg_task.get())
            eid = int(self.asg_emp.get())
            rid = int(self.asg_role.get())
            backend.add_employee_to_task(tid, eid, rid)
            messagebox.showinfo("Thành công", "Đã phân công thành công")
            self.asg_task.delete(0, tk.END)
            self.asg_emp.delete(0, tk.END)
            self.asg_role.delete(0, tk.END)
        except ValueError:
            messagebox.showwarning("Validation", "ID phải là số nguyên")
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    # --- Build Update Task Tab ---
    def build_update_task(self, frame):
        """
        Xây dựng giao diện cập nhật Task (EndDate, Deadline, Xóa Task).
        """
        # Dùng Notebook nhỏ để chọn 3 chức năng
        up_nb = ttk.Notebook(frame)
        up_nb.pack(fill='x', padx=5, pady=5)
        # Sub-tab EndDate
        tab_end = ttk.Frame(up_nb)
        up_nb.add(tab_end, text="Update EndDate")
        ttk.Label(tab_end, text="TaskID*").grid(row=0, column=0, sticky='e')

        self.end_task = ttk.Entry(tab_end, width=10)
        self.end_task.grid(row=0, column=1)
        ttk.Label(tab_end, text="EmployeeID*").grid(row=1, column=0, sticky='e')

        self.end_emp = ttk.Entry(tab_end, width=10)
        self.end_emp.grid(row=1, column=1)
        ttk.Label(tab_end, text="EndDateTime*").grid(row=2, column=0, sticky='e')

        self.end_date = ttk.Entry(tab_end, width=20)
        self.end_date.grid(row=2, column=1)
        ttk.Button(tab_end, text="Submit", command=self.submit_end).grid(row=3, column=0, columnspan=2, pady=5)

        # Sub-tab Deadline
        tab_dead = ttk.Frame(up_nb)
        up_nb.add(tab_dead, text="Update Deadline")

        ttk.Label(tab_dead, text="TaskID*").grid(row=0, column=0, sticky='e')
        self.dead_task = ttk.Entry(tab_dead, width=10)
        self.dead_task.grid(row=0, column=1)

        ttk.Label(tab_dead, text="New Deadline*").grid(row=1, column=0, sticky='e')
        self.dead_date = ttk.Entry(tab_dead, width=20)
        self.dead_date.grid(row=1, column=1)
        ttk.Button(tab_dead, text="Submit", command=self.submit_deadline).grid(row=2, column=0, columnspan=2, pady=5)

        # Sub-tab Delete
        tab_del = ttk.Frame(up_nb)
        up_nb.add(tab_del, text="Delete Task")

        ttk.Label(tab_del, text="TaskID*").grid(row=0, column=0, sticky='e')
        self.del_task = ttk.Entry(tab_del, width=10)
        self.del_task.grid(row=0, column=1)

        ttk.Button(tab_del, text="Load", command=self.load_delete).grid(row=0, column=2, padx=5)
        self.del_info = tk.Text(tab_del, width=40, height=6)
        self.del_info.grid(row=1, column=0, columnspan=3, pady=5)
        ttk.Button(tab_del, text="Delete", command=self.submit_delete).grid(row=2, column=0, columnspan=3, pady=5)

    def submit_end(self):
        """
        Cập nhật ngày hoàn thành (EndDate) cho Task.
        """
        try:
            tid = int(self.end_task.get())
            eid = int(self.end_emp.get())
            dt = self.end_date.get()
        except Exception:
            messagebox.showwarning("Validation", "Vui lòng nhập đúng kiểu dữ liệu")
            return
        try:
            backend.update_employee_task_enddate(tid, eid, dt)
            messagebox.showinfo("Thành công", "Đã cập nhật ngày hoàn thành")
        except Exception as ex:
            messagebox.showerror("Lỗi", f"Không thể cập nhật: {ex}")

    def submit_deadline(self):
        """
        Cập nhật deadline cho Task.
        """
        try:
            tid = int(self.dead_task.get())
            dt = self.dead_date.get()
        except Exception:
            messagebox.showwarning("Validation", "Vui lòng nhập đúng kiểu dữ liệu")
            return
        try:
            backend.update_task_deadline(tid, dt)
            messagebox.showinfo("Thành công", "Đã cập nhật deadline")
        except Exception as ex:
            messagebox.showerror("Lỗi", f"Không thể cập nhật: {ex}")

    def load_delete(self):
        """
        Tải thông tin Task để xác nhận trước khi xóa.
        """
        try:
            tid = int(self.del_task.get())
            rec = backend.get_task_by_id(tid)
            self.del_info.delete("1.0", tk.END)
            if rec and len(rec) > 0:
                task = rec[0]
                text = pretty_task(task)
            else:
                text = "Không tìm thấy"
            self.del_info.insert(tk.END, text)
        except Exception as ex:
            messagebox.showerror("Lỗi", f"Không thể tải thông tin: {ex}")

    def submit_delete(self):
        """
        Xác nhận và xóa Task.
        """
        # Xác nhận trước khi xóa
        if not messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa task này?"):
            return
        try:
            backend.delete_task(int(self.del_task.get()))
            messagebox.showinfo("Thành công", "Task đã được xóa")
            self.del_info.delete("1.0", tk.END)
        except Exception as ex:
            messagebox.showerror("Lỗi", f"Không thể xóa: {ex}")

    # --- Build Add Role Tab ---
    def build_role_tab(self, frame):
        """
        Xây dựng giao diện thêm Role mới.
        """
        # Hiển thị bảng Role để tham chiếu
        cols = ['RoleID', 'RoleName', 'Description']
        tree = ttk.Treeview(frame, columns=cols, show='headings', height=7)
        for c in cols:
            tree.heading(c, text=c)
        tree.grid(row=0, column=0, columnspan=3, pady=5)
        # Load data
        try:
            rows = backend.show_roles()
            for r in rows:
                tree.insert('', tk.END, values=r)
        except Exception:
            pass
        # Form nhập mới
        ttk.Label(frame, text="RoleName*").grid(row=1, column=0, sticky='e')
        self.role_name = ttk.Entry(frame, width=20)
        self.role_name.grid(row=1, column=1)
        ttk.Label(frame, text="Description").grid(row=2, column=0, sticky='e')
        self.role_desc = ttk.Entry(frame, width=20)
        self.role_desc.grid(row=2, column=1)

        ttk.Button(frame, text="Add Role", command=self.submit_role).grid(row=3, column=0, columnspan=2, pady=5)

    def submit_role(self):
        """
        Thêm Role mới vào hệ thống.
        """
        # Kiểm tra RoleName bắt buộc
        rn = self.role_name.get()
        if not rn:
            messagebox.showwarning("Validation", "RoleName* là bắt buộc")
            return
        try:
            backend.add_role(rn, self.role_desc.get())
            messagebox.showinfo("Thành công", "Đã thêm Role")
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    # --- Build Add Task Type Tab ---
    def build_type_tab(self, frame):
        """
        Xây dựng giao diện thêm TaskType mới.
        """
        cols = ['TaskTypeID', 'TypeName', 'Description']
        tree = ttk.Treeview(frame, columns=cols, show='headings', height=10)
        for c in cols:
            tree.heading(c, text=c)
        tree.grid(row=0, column=0, columnspan=3, pady=5)
        try:
            rows = backend.show_tasktypes()
            for r in rows:
                tree.insert('', tk.END, values=r)
        except Exception:
            pass
        ttk.Label(frame, text="TypeName*").grid(row=1, column=0, sticky='e')
        self.tt_name = ttk.Entry(frame, width=20)
        self.tt_name.grid(row=1, column=1)
        ttk.Label(frame, text="Description").grid(row=2, column=0, sticky='e')
        self.tt_desc = ttk.Entry(frame, width=20)
        self.tt_desc.grid(row=2, column=1)
        ttk.Button(frame, text="Add Type", command=self.submit_type).grid(row=3, column=0, columnspan=2, pady=5)

    def submit_type(self):
        """
        Thêm TaskType mới vào hệ thống.
        """
        tn = self.tt_name.get()
        if not tn:
            messagebox.showwarning("Validation", "TypeName* là bắt buộc")
            return
        try:
            backend.add_tasktype(tn, self.tt_desc.get())
            messagebox.showinfo("Thành công", "Đã thêm Task Type")
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    # --- Build Search Tasks Tab ---
    def build_search_tab(self, frame):
        """
        Xây dựng giao diện tìm kiếm Task theo ProjectID.
        """
        ttk.Label(frame, text="ProjectID*").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.st_pid = ttk.Entry(frame, width=10)
        self.st_pid.grid(row=0, column=1)
        ttk.Button(frame, text="Search", command=self.search_tasks).grid(row=0, column=2, padx=5)
        cols = ['TaskID', 'TaskName', 'Type', 'Assigned', 'Deadline']
        self.st_tree = ttk.Treeview(frame, columns=cols, show='headings', height=5)
        for c in cols:
            self.st_tree.heading(c, text=c)
        self.st_tree.grid(row=1, column=0, columnspan=3, pady=5)

    def search_tasks(self):
        """
        Tìm kiếm và hiển thị các Task theo ProjectID.
        """
        try:
            pid = int(self.st_pid.get())
        except Exception:
            messagebox.showwarning("Validation", "ProjectID phải là số")
            return
        try:
            rows = backend.get_tasks_by_project(pid)
            for i in self.st_tree.get_children():
                self.st_tree.delete(i)
            for r in rows:
                self.st_tree.insert('', tk.END, values=r)
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))
def pretty_task(task):
    """
    Trả về chuỗi mô tả thông tin task (dạng đẹp)
    """
    tid, name, typeid, assigned, deadline, pid = task
    return (f"Task ID: {tid}\n"
            f"Task Name: {name}\n"
            f"Task Type ID: {typeid}\n"
            f"Assigned Date: {assigned}\n"
            f"Deadline: {deadline}\n"
            f"Project ID: {pid}")