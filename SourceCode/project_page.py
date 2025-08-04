import tkinter as tk
from tkinter import ttk, messagebox
import backend

class ProjectPage(ttk.Frame):
    """
    ProjectPage là frame quản lý các chức năng liên quan đến Project:
    - Thêm mới Project
    - Cập nhật Project
    - Phân công nhân viên vào Project
    - Xem thông tin Project
    """
    def __init__(self, parent, controller, main_menu_class):
        super().__init__(parent)
        self.controller = controller    # Lưu controller để dùng trong nút Back
        self.main_menu_class = main_menu_class
        # Tiêu đề chung cho Module Project
        ttk.Label(self, text="Project Module", font=('Helvetica', 16)).pack(pady=10)
        ttk.Button(self, text="Back", command=lambda: controller.show_frame(main_menu_class)).pack(pady=5)

        # Tạo 1 Notebook để chia thành 4 tab chức năng
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # ===== Tab 1: Thêm Project =====
        self.tab_add = ttk.Frame(notebook)
        notebook.add(self.tab_add, text="Add Project")
        self.build_add_tab(self.tab_add)

        # ===== Tab 2: Cập nhật Project =====
        self.tab_update = ttk.Frame(notebook)
        notebook.add(self.tab_update, text="Update Projects")
        self.build_update_tab(self.tab_update)

        # ===== Tab 3: Phân công nhân viên =====
        self.tab_assign = ttk.Frame(notebook)
        notebook.add(self.tab_assign, text="Assign Employee")
        self.build_assign_tab(self.tab_assign)

        # ===== Tab 4: Xem Project =====
        self.tab_search = ttk.Frame(notebook)
        notebook.add(self.tab_search, text="View Projects")
        self.build_search_tab(self.tab_search)

    # --- Tab Thêm Project ---
    def build_add_tab(self, frame):
        # Danh sách các trường, * là bắt buộc
        labels = ['Name', 'Start Date', 'Description', 'Status*']
        self.add_entries = {}

        # Tạo label + entry cho mỗi trường
        for i, lbl in enumerate(labels):
            ttk.Label(frame, text=lbl).grid(row=i, column=0, sticky='e', padx=5, pady=5)
            e = ttk.Entry(frame, width=30)
            e.grid(row=i, column=1, padx=5, pady=5)
            self.add_entries[lbl] = e

        # Nút Submit gọi hàm thêm project
        ttk.Button(frame, text="Submit", command=self.submit_add) \
            .grid(row=len(labels), column=0, columnspan=2, pady=10)

    def submit_add(self):
        # Đọc giá trị người dùng nhập
        vals = {lbl: e.get() for lbl, e in self.add_entries.items()}
        # Kiểm tra các trường bắt buộc
        for req in ['Name', 'Start Date', 'Status*']:
            if not vals[req]:
                messagebox.showerror("Error", f"{req} là bắt buộc!")
                return
        try:
            # Gọi backend để thêm project, nhận về project ID mới
            pid = backend.add_project(
                vals['Name'], vals['Start Date'], vals['Description'], vals['Status*']
            )
            messagebox.showinfo("Thành công", f"Project ID {pid} đã được tạo!")
            # Xóa form sau khi thêm
            for e in self.add_entries.values():
                e.delete(0, tk.END)
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể thêm project: {ex}")

    # --- Tab Cập nhật Project ---
    def build_update_tab(self, frame):
        # Nhập Project ID để load thông tin
        ttk.Label(frame, text="Project ID:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.upd_id = ttk.Entry(frame, width=10)
        self.upd_id.grid(row=0, column=1, sticky='w')
        ttk.Button(frame, text="Load", command=self.load_update).grid(row=0, column=2, padx=5)

        # Các trường có thể cập nhật
        fields = ['Name', 'Start Date', 'Description', 'Status']
        self.upd_entries = {}
        for i, fld in enumerate(fields, start=1):
            ttk.Label(frame, text=fld).grid(row=i, column=0, sticky='e', padx=5, pady=5)
            e = ttk.Entry(frame, width=60)
            e.grid(row=i, column=1, columnspan=2, padx=5, pady=5)
            self.upd_entries[fld] = e

        # Nút update gọi hàm cập nhật project
        ttk.Button(frame, text="Update", command=self.submit_update) \
            .grid(row=len(fields)+1, column=0, columnspan=3, pady=10)

    def load_update(self):
        # Load thông tin project theo ID
        pid = self.upd_id.get()
        try:
            rec = backend.get_project_by_id(int(pid))
            if not rec or not rec[0]:
                messagebox.showerror("Error", "Không tìm thấy Project ID này!")
                return
            rec = rec[0]
            mapping = {
                'Name': rec[1],
                'Start Date': rec[2],
                'Description': rec[4],
                'Status': rec[5]
            }
            for fld in self.upd_entries:
                e = self.upd_entries[fld]
                e.delete(0, tk.END)
                if mapping[fld] is not None:
                    e.insert(0, str(mapping[fld]))
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể tải thông tin: {ex}")

    def submit_update(self):
        # Đọc giá trị mới và gọi backend cập nhật
        pid = int(self.upd_id.get())
        fields = ['Name', 'Start Date','End Date', 'Description', 'Status']
        vals = [
                    self.upd_entries['Name'].get() or None,
                    self.upd_entries['Start Date'].get() or None,
                    None,  # End Date
                    self.upd_entries['Description'].get() or None,
                    self.upd_entries['Status'].get() or None
                ]
        backend.update_project(pid, *vals)
        try:
            backend.update_project(pid, *vals)
            messagebox.showinfo("Thành công", "Project đã được cập nhật")
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể tải được thông tin: {ex}")

    # --- Tab Phân công nhân viên vào Project ---
    def build_assign_tab(self, frame):
        # Nhập Project ID để load thông tin nhân viên
        ttk.Label(frame, text="Project ID").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.asg_id = ttk.Entry(frame, width=10)
        self.asg_id.grid(row=0, column=1, sticky='w')
        ttk.Button(frame, text="Show Employees", command=self.load_assign).grid(row=0, column=2, padx=5)

        # Treeview để hiển thị danh sách nhân viên trong project
        cols = ["EmpID", "Name", "RoleID"]
        self.asg_tree = ttk.Treeview(frame, columns=cols, show='headings', height=10)
        for c in cols:
            self.asg_tree.heading(c, text=c)
        self.asg_tree.grid(row=1, column=0, columnspan=3, pady=5)

        # Nhập Employee ID và RoleID để thao tác
        ttk.Label(frame, text="Employee ID:").grid(row=2, column=0, pady=5)
        self.emp_id = ttk.Entry(frame, width=10)
        self.emp_id.grid(row=2, column=1, pady=5)
        ttk.Label(frame, text="Role ID:").grid(row=2, column=2, pady=5)
        self.role_id = ttk.Entry(frame, width=10)
        self.role_id.grid(row=2, column=3, pady=5)

        # Các nút Add/Remove/Update Role
        ttk.Button(frame, text="Add", command=self.add_emp).grid(row=4, column=0)
        ttk.Button(frame, text="Remove", command=self.remove_emp).grid(row=4, column=1)
        ttk.Button(frame, text="Update Role", command=self.update_emp_role).grid(row=4, column=2)

    def load_assign(self):
        # Gọi backend để lấy danh sách nhân viên theo Project ID
        pid = int(self.asg_id.get())
        try:
            rows = backend.get_employees_by_project(pid)
            # Xóa dữ liệu cũ
            for i in self.asg_tree.get_children():
                self.asg_tree.delete(i)
            # Thêm dữ liệu mới
            for r in rows:
                self.asg_tree.insert('', 'end', values=r)
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể tải danh sách nhân viên: {ex}")

    def add_emp(self):
        # Thêm nhân viên vào project
        pid = int(self.asg_id.get())
        eid = int(self.emp_id.get())
        rid = int(self.role_id.get())
        backend.add_employee_to_project(pid, eid, rid)
        messagebox.showinfo("Thành công", f"Nhân viên {eid} đã được thêm vào Project {pid} với Role {rid}")

    def remove_emp(self):
        # Xóa nhân viên khỏi project
        pid = int(self.asg_id.get())
        eid = int(self.emp_id.get())
        backend.remove_employee_from_project(pid, eid)
        messagebox.showinfo("Thành công", f"Nhân viên {eid} đã được xóa khỏi Project {pid}")

    def update_emp_role(self):
        # Cập nhật Role của nhân viên trong project
        pid = int(self.asg_id.get())
        eid = int(self.emp_id.get())
        rid = int(self.role_id.get())
        backend.update_employee_role(pid, eid, rid)
        messagebox.showinfo("Thành công", f"Role của nhân viên {eid} trong Project {pid} đã được cập nhật thành {rid}")

    # --- Tab Xem thông tin Project ---
    def build_search_tab(self, frame):
        # Nhập Project ID để tìm kiếm
        ttk.Label(frame, text="Project ID:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
        self.src_id = ttk.Entry(frame, width=10)
        self.src_id.grid(row=0, column=1, sticky='w')
        ttk.Button(frame, text="Search", command=self.search_proj).grid(row=0, column=2, padx=5)

        # Text widget để hiển thị kết quả
        self.search_txt = tk.Text(frame, width=70, height=6)
        self.search_txt.grid(row=1, column=0, columnspan=3, pady=10)

    def search_proj(self):
        # Tìm kiếm và hiển thị thông tin project theo ID
        pid = int(self.src_id.get())
        try:
            rec = backend.get_project_by_id(pid)
            self.search_txt.delete("1.0", tk.END)  # Xóa nội dung cũ
            if rec and len(rec) > 0:
                proj = rec[0]
                text = pretty_project(proj)
            else:
                text = "Không tìm thấy Project ID này!"
            self.search_txt.insert(tk.END, text)
        except Exception as ex:
            messagebox.showerror("Error", f"Không thể tìm kiếm: {ex}")

def pretty_project(project):
    """
    Trả về chuỗi mô tả thông tin project (dạng đẹp)
    """
    pid, name, start, end, desc, status = project
    return (f"Project ID: {pid}\n"
            f"Name: {name}\n"
            f"Start Date: {start}\n"
            f"End Date: {end}\n"
            f"Description: {desc}\n"
            f"Status: {status}")