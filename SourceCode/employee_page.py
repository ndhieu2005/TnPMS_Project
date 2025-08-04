import tkinter as tk
from tkinter import ttk, messagebox
import backend

class EmployeePage(ttk.Frame):
    """
    EmployeePage là frame quản lý các chức năng liên quan đến Employee:
    - Thêm mới nhân viên
    - Xóa nhân viên
    - Tìm kiếm nhân viên
    - Cập nhật thông tin nhân viên
    """
    def __init__(self, parent, controller,main_menu_class):
        super().__init__(parent)
        self.controller = controller
        self.main_menu_class = main_menu_class 
        ttk.Label(self, text="Employee Module", font=('Helvetica', 16)).pack(pady=10)
        ttk.Button(self, text="Back", command=lambda: controller.show_frame(main_menu_class)).pack(pady=5)
        # Notebook chia 4 tab
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Thêm nhân viên
        tab_add = ttk.Frame(notebook)
        notebook.add(tab_add, text="Add Employee")
        self.build_add_tab(tab_add)
        
        # Tab 2: Xóa nhân viên
        tab_del = ttk.Frame(notebook)
        notebook.add(tab_del, text="Delete Employee")
        self.build_delete_tab(tab_del)
        
        # Tab 3: Tìm kiếm nhân viên
        tab_search = ttk.Frame(notebook)
        notebook.add(tab_search, text="Search Employee")
        self.build_search_tab(tab_search)
        
        # Tab 4: Chỉnh sửa nhân viên
        tab_update = ttk.Frame(notebook)
        notebook.add(tab_update, text="Update Employee")
        self.build_update_tab(tab_update)

    # --- Tab Thêm nhân viên ---
    def build_add_tab(self, frame):
        """
        Xây dựng giao diện thêm nhân viên mới.
        """
        labels = ['Name*', 'Position*', 'Phone', 'Email*', 'Rate']
        self.add_entries = {}
        for i, lbl in enumerate(labels):
            ttk.Label(frame, text=lbl).grid(row=i, column=0, sticky='e', padx=5, pady=5)
            e = ttk.Entry(frame, width=30)
            e.grid(row=i, column=1, padx=5, pady=5)
            self.add_entries[lbl] = e
        ttk.Button(frame, text="Submit", command=self.submit_add).grid(
            row=len(labels), column=0, columnspan=2, pady=10)

    def submit_add(self):
        """
        Xử lý sự kiện thêm nhân viên mới.
        """
        vals = {lbl: e.get() for lbl, e in self.add_entries.items()}
        # Validate các trường bắt buộc
        for req in ['Name*', 'Position*', 'Email*']:
            if not vals[req]:
                messagebox.showwarning("Validation", f"{req} là bắt buộc")
                return
        try:
            emp_id = backend.add_employee(
                vals['Name*'], vals['Position*'],
                vals['Phone'], vals['Email*'],
                float(vals['Rate']) if vals['Rate'] else None
            )
            messagebox.showinfo("Thành công", f"Employee ID {emp_id} created")
            for e in self.add_entries.values():
                e.delete(0, tk.END)
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    # --- Tab Xóa nhân viên ---
    def build_delete_tab(self, frame):
        """
        Xây dựng giao diện xóa nhân viên.
        """
        ttk.Label(frame, text="Employee ID*").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.del_id = ttk.Entry(frame, width=15)
        self.del_id.grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame, text="Load", command=self.load_del_employee).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(frame, text="Delete", command=self.submit_delete).grid(row=1, column=0, columnspan=3, pady=10)

        self.del_info = tk.Text(frame, width=40, height=8, state='disabled')
        self.del_info.grid(row=2, column=0, columnspan=3, pady=5)

    def load_del_employee(self):
        """
        Tải thông tin nhân viên theo ID để xác nhận trước khi xóa.
        """
        eid = self.del_id.get()
        if not eid.isdigit():
            messagebox.showwarning("Validation", "Employee ID phải là số nguyên")
            return
        try:
            rec = backend.get_employee_by_id(int(eid))
            self.del_info.config(state='normal')
            self.del_info.delete("1.0", tk.END)
            if rec:
                # Nếu rec là tuple với các trường (EmployeeID, Name, Position, Phone, Email)
                text = (f"ID: {rec[0]}\n"
                        f"Name: {rec[1]}\n"
                        f"Position: {rec[2]}\n"
                        f"Phone: {rec[4]}\n"
                        f"Email: {rec[5]}\n")
            else:
                text = "Không tìm thấy nhân viên này!"
            self.del_info.insert(tk.END, text)
            self.del_info.config(state='disabled')
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    def submit_delete(self):
        """
        Xác nhận và xóa nhân viên theo ID.
        """
        eid = self.del_id.get()
        if not eid.isdigit():
            messagebox.showwarning("Validation", "Employee ID phải là số")
            return
        if not messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa?"):
            return
        try:
            backend.delete_employee(int(eid))
            messagebox.showinfo("Thành công", f"Employee {eid} deleted")
            self.del_id.delete(0, tk.END)
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    # --- Tab Tìm kiếm nhân viên ---
    def build_search_tab(self, frame):
        """
        Xây dựng giao diện tìm kiếm nhân viên với nhiều tiêu chí.
        """
        # Sub-notebook cho 6 loại search
        snb = ttk.Notebook(frame)
        snb.pack(fill='both', expand=True)
        # 1. Theo ID
        f1 = ttk.Frame(snb)
        snb.add(f1, text="By ID")
        ttk.Label(f1, text="Employee ID").grid(row=0, column=0, sticky='e', pady=5)
        self.search_id = ttk.Entry(f1, width=10)
        self.search_id.grid(row=0, column=1, pady=5)
        ttk.Button(f1, text="Search", command=self.search_by_id).grid(row=0, column=2, padx=5)
        self.tbl1 = self._make_search_table(f1, row=1)

        # 2. Không có task
        f2 = ttk.Frame(snb)
        snb.add(f2, text="No Task")
        ttk.Button(f2, text="Load", command=self.search_no_task).grid(row=0, column=0, pady=5, columnspan=3)
        self.tbl2 = self._make_search_table(f2, row=1)

        # 3. Không tham gia project
        f3 = ttk.Frame(snb)
        snb.add(f3, text="No Project")
        ttk.Button(f3, text="Load", command=self.search_no_project).grid(row=0, column=0, pady=5, columnspan=3)
        self.tbl3 = self._make_search_table(f3, row=1)

        # 4. Task > N
        f4 = ttk.Frame(snb)
        snb.add(f4, text="Task Count > N")
        ttk.Label(f4, text="N:").grid(row=0, column=0)
        self.task_count_n = ttk.Entry(f4, width=5)
        self.task_count_n.grid(row=0, column=1)
        ttk.Button(f4, text="Load", command=self.load_task_count).grid(row=0, column=2)
        self.tbl_task_count = self._make_search_table(f4, row=1, cols=["EmployeeID", "Name", "TaskCount"])

        # 5. Project > N
        f5 = ttk.Frame(snb)
        snb.add(f5, text="Project Count > N")
        ttk.Label(f5, text="N:").grid(row=0, column=0)
        self.project_count_n = ttk.Entry(f5, width=5)
        self.project_count_n.grid(row=0, column=1)
        ttk.Button(f5, text="Load", command=self.load_project_count).grid(row=0, column=2)
        self.tbl_project_count = self._make_search_table(f5, row=1, cols=["EmployeeID", "Name", "Position", "ProjectCount"])

        # 6. Theo Role
        f6 = ttk.Frame(snb)
        snb.add(f6, text="By Role")
        ttk.Label(f6, text="Role ID").grid(row=0, column=0, pady=5)
        self.filter_role = ttk.Entry(f6, width=5)
        self.filter_role.grid(row=0, column=1)
        ttk.Button(f6, text="Search", command=self.search_by_role).grid(row=0, column=2, padx=5)
        self.tbl6 = self._make_search_table(f6, row=1)

    def load_task_count(self):
        """
        Tìm kiếm nhân viên có số lượng task lớn hơn N.
        """
        n = self.task_count_n.get()
        if not n.isdigit():
            messagebox.showwarning("Lỗi", "N phải là số nguyên")
            return
        try:
            rows = backend.get_employees_by_task_count(int(n))
            for i in self.tbl_task_count.get_children():
                self.tbl_task_count.delete(i)
            for emp in rows:
                # emp = (EmployeeID, Name, TaskCount)
                self.tbl_task_count.insert('', 'end', values=(emp[0], emp[1], emp[2]))
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    def load_project_count(self):
        """
        Tìm kiếm nhân viên có số lượng project lớn hơn N.
        """
        n = self.project_count_n.get()
        if not n.isdigit():
            messagebox.showwarning("Lỗi", "N phải là số nguyên")
            return
        try:
            rows = backend.get_employees_by_project_count(int(n))
            for i in self.tbl_project_count.get_children():
                self.tbl_project_count.delete(i)
            for emp in rows:
                # emp = (EmployeeID, Name, ProjectCount, Position)
                self.tbl_project_count.insert('', 'end', values=(emp[0], emp[1], emp[2], emp[3]))
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    def _make_search_table(self, parent, row=1, column=0, colspan=3, cols=None):
        """
        Tạo bảng Treeview cho kết quả tìm kiếm.
        """
        if cols is None:
            cols = ['EmployeeID', 'Name', 'Position', 'Phone', 'Email']
        table = ttk.Treeview(parent, columns=cols, show='headings', height=5)
        for c in cols:
            table.heading(c, text=c)
        table.grid(row=row, column=column, columnspan=colspan, sticky='nsew', pady=5)
        return table

    def _populate(self, table, rows):
        """
        Đổ dữ liệu vào bảng Treeview.
        """
        for i in table.get_children():
            table.delete(i)
        for r in rows:
            table.insert('', tk.END, values=r)

    def search_by_id(self):
        """
        Tìm kiếm nhân viên theo ID.
        """
        eid = self.search_id.get()
        if not eid.isdigit():
            messagebox.showwarning("Validation", "ID phải là số")
            return
        try:
            rec = backend.get_employee_by_id(int(eid))
            self._populate(self.tbl1, [rec] if rec else [])
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    def search_no_task(self):
        """
        Tìm kiếm nhân viên không có task nào.
        """
        rows = backend.get_employees_with_no_tasks()
        self._populate(self.tbl2, rows)

    def search_no_project(self):
        """
        Tìm kiếm nhân viên không tham gia project nào.
        """
        rows = backend.get_employees_with_no_projects()
        self._populate(self.tbl3, rows)

    def search_task_count(self):
        """
        Tìm kiếm nhân viên theo số lượng task.
        """
        n = self.filter_n.get()
        if not n.isdigit():
            messagebox.showwarning("Validation", "N phải là số")
            return
        rows = backend.get_employees_by_task_count(int(n))
        self._populate(self.tbl4, rows)

    def search_project_count(self):
        """
        Tìm kiếm nhân viên theo số lượng project.
        """
        n = self.filter_n.get()
        if not n.isdigit():
            messagebox.showwarning("Validation", "N phải là số")
            return
        rows = backend.get_employees_by_project_count(int(n))
        self._populate(self.tbl5, rows)

    def search_by_role(self):
        """
        Tìm kiếm nhân viên theo Role ID.
        """
        rid = self.filter_role.get()
        if not rid.isdigit():
            messagebox.showwarning("Validation", "Role ID phải là số")
            return
        rows = backend.get_employees_by_role(int(rid))
        self._populate(self.tbl6, rows)

    # --- Tab Update Employee ---
    def build_update_tab(self, frame):
        """
        Xây dựng giao diện cập nhật thông tin nhân viên.
        """
        ttk.Label(frame, text="Employee ID").grid(row=0, column=0, sticky='e', pady=5)
        self.upd_id = ttk.Entry(frame, width=10)
        self.upd_id.grid(row=0, column=1, pady=5)
        ttk.Button(frame, text="Load", command=self.load_update).grid(row=0, column=2, padx=5)
        fields = ['Name', 'Position', 'Phone', 'Email', 'Rate']
        self.upd_entries = {}
        for i, fld in enumerate(fields, start=1):
            ttk.Label(frame, text=fld).grid(row=i, column=0, sticky='e', pady=2)
            e = ttk.Entry(frame, width=30)
            e.grid(row=i, column=1, columnspan=2, pady=2)
            self.upd_entries[fld] = e
        ttk.Button(frame, text="Update", command=self.submit_update).grid(
            row=len(fields)+1, column=0, columnspan=3, pady=10)

    def load_update(self):
        """
        Tải thông tin nhân viên để cập nhật.
        """
        eid = self.upd_id.get()
        if not eid.isdigit():
            messagebox.showwarning("Validation", "ID phải là số")
            return
        try:
            rec = backend.get_employee_by_id(int(eid))
            if not rec:
                messagebox.showinfo("Info", "Không tìm thấy")
                return
            # rec = (EmployeeID, Name, Position, Phone, Email, Rate)
            for fld, val in zip(self.upd_entries.keys(), rec[1:]):
                e = self.upd_entries[fld]
                e.delete(0, tk.END)
                if val is not None:
                    e.insert(0, str(val))
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))

    def submit_update(self):
        """
        Cập nhật thông tin nhân viên.
        """
        eid = self.upd_id.get()
        if not eid.isdigit():
            messagebox.showwarning("Validation", "ID phải là số")
            return
        params = {fld: e.get() or None for fld, e in self.upd_entries.items()}
        try:
            backend.update_employee(int(eid), **params)
            messagebox.showinfo("Thành công", "Employee updated")
        except Exception as ex:
            messagebox.showerror("Lỗi", str(ex))
