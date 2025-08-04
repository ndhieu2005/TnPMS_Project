import tkinter as tk
from tkinter import ttk, messagebox
import backend

class OverviewPage(ttk.Frame):
    """
    OverviewPage là frame tổng hợp các báo cáo và thống kê:
    - Tổng quan dự án
    - Chi phí lao động theo dự án
    - Chi phí lao động theo giai đoạn
    """
    def __init__(self, parent, controller,main_menu_class):
        super().__init__(parent)
        self.controller = controller
        self.main_menu_class = main_menu_class
        ttk.Label(self, text="Overview Module", font=('Helvetica', 16)).pack(pady=10)
        ttk.Button(self, text="Back", command=lambda: controller.show_frame(main_menu_class)).pack(pady=5)
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Tab 1: Project Overview Report
        tab1 = ttk.Frame(notebook)
        notebook.add(tab1, text="Project Overview")
        self.build_project_overview(tab1)

        # Tab 2: Labor Cost by Project
        tab2 = ttk.Frame(notebook)
        notebook.add(tab2, text="Project Labor Cost")
        self.build_cost_by_project(tab2)

        # Tab 3: Labor Cost by Period
        tab3 = ttk.Frame(notebook)
        notebook.add(tab3, text="Labor Cost Period")
        self.build_cost_by_period(tab3)

    def build_project_overview(self, frame):
        """
        Xây dựng giao diện báo cáo tổng quan dự án.
        """
        frm = ttk.Frame(frame)
        frm.pack(pady=5)
        ttk.Label(frm, text="Months Back").grid(row=0, column=0, padx=5)
        self.ov_months = ttk.Entry(frm, width=5)
        self.ov_months.insert(0, "3")
        self.ov_months.grid(row=0, column=1, padx=5)
        ttk.Label(frm, text="Alert Threshold (days)").grid(row=0, column=2, padx=5)
        self.ov_days = ttk.Entry(frm, width=5)
        self.ov_days.insert(0, "7")
        self.ov_days.grid(row=0, column=3, padx=5)
        ttk.Button(frm, text="Fetch", command=self.fetch_overview).grid(row=0, column=4, padx=5)

        cols = [
            'ProjectID', 'Name', 'Status', 'TotalTasks', 'CompletedTasks',
            'CompletionRate', 'DaysToDeadline', 'Alert'
        ]
        self.ov_tree = ttk.Treeview(frame, columns=cols, show='headings', height=8)
        for c in cols:
            self.ov_tree.heading(c, text=c)
            self.ov_tree.column(c, width=100, anchor='center')
        self.ov_tree.pack(fill='both', expand=True, pady=10)

    def fetch_overview(self):
        """
        Lấy dữ liệu tổng quan dự án từ backend và hiển thị.
        """
        try:
            months = int(self.ov_months.get())
            days = int(self.ov_days.get())
        except ValueError:
            messagebox.showwarning("Validation", "Months and days must be integers")
            return
        try:
            rows = backend.get_project_overview(days, months)
            for i in self.ov_tree.get_children():
                self.ov_tree.delete(i)
            for r in rows:
                self.ov_tree.insert('', tk.END, values=r)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def build_cost_by_project(self, frame):
        """
        Xây dựng giao diện báo cáo chi phí lao động theo dự án.
        """
        frm = ttk.Frame(frame)
        frm.pack(pady=5)
        ttk.Label(frm, text="Project ID").grid(row=0, column=0, padx=5)
        self.cp_pid = ttk.Entry(frm, width=10)
        self.cp_pid.grid(row=0, column=1, padx=5)
        ttk.Button(frm, text="Fetch Cost", command=self.fetch_cost_by_project).grid(row=0, column=2, padx=5)

        cols = ['TaskID', 'TaskName', 'TaskType', 'TaskCost']
        self.cp_tree = ttk.Treeview(frame, columns=cols, show='headings', height=6)
        for c in cols:
            self.cp_tree.heading(c, text=c)
            self.cp_tree.column(c, width=100, anchor='center')
        self.cp_tree.pack(fill='both', pady=5)

        self.cp_total = ttk.Label(frame, text="Total Cost: ")
        self.cp_total.pack(pady=5)

    def fetch_cost_by_project(self):
        """
        Lấy và hiển thị chi phí lao động theo từng task của dự án.
        """
        pid = self.cp_pid.get()
        if not pid.isdigit():
            messagebox.showwarning("Validation", "Project ID must be integer")
            return
        try:
            # get two result-sets: tasks and total
            tasks, total = backend.get_labor_cost_by_project(int(pid))
            # populate tasks
            for i in self.cp_tree.get_children():
                self.cp_tree.delete(i)
            for r in tasks:
                self.cp_tree.insert('', tk.END, values=r)
            self.cp_total.config(text=f"Total Cost: {total}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def build_cost_by_period(self, frame):
        """
        Xây dựng giao diện báo cáo chi phí lao động theo giai đoạn.
        """
        frm = ttk.Frame(frame)
        frm.pack(pady=5)
        ttk.Label(frm, text="From (YYYY-MM-DD)").grid(row=0, column=0, padx=5)
        self.cb_from = ttk.Entry(frm, width=12)
        self.cb_from.grid(row=0, column=1, padx=5)
        ttk.Label(frm, text="To (YYYY-MM-DD)").grid(row=0, column=2, padx=5)
        self.cb_to = ttk.Entry(frm, width=12)
        self.cb_to.grid(row=0, column=3, padx=5)
        ttk.Label(frm, text="Group By").grid(row=0, column=4, padx=5)
        self.cb_group = ttk.Combobox(frm, values=['MONTH', 'QUARTER', 'YEAR'], width=8)
        self.cb_group.current(0)
        self.cb_group.grid(row=0, column=5, padx=5)
        ttk.Button(frm, text="Fetch", command=self.fetch_cost_by_period).grid(row=0, column=6, padx=5)

        cols = ['Period', 'Cost']
        self.cb_tree = ttk.Treeview(frame, columns=cols, show='headings', height=8)
        for c in cols:
            self.cb_tree.heading(c, text=c)
            self.cb_tree.column(c, width=120, anchor='center')
        self.cb_tree.pack(fill='both', expand=True, pady=10)

    def fetch_cost_by_period(self):
        """
        Lấy và hiển thị chi phí lao động theo từng giai đoạn.
        """
        frm = self.cb_from.get()
        to = self.cb_to.get()
        grp = self.cb_group.get()
        try:
            rows = backend.get_labor_cost_by_period(frm, to, grp)
            for i in self.cb_tree.get_children():
                self.cb_tree.delete(i)
            for r in rows:
                self.cb_tree.insert('', tk.END, values=r)
        except Exception as e:
            messagebox.showerror("Error", str(e))