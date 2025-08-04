import tkinter as tk
from tkinter import ttk, messagebox
import backend
from project_page import ProjectPage
from task_page import TaskPage
from employee_page import EmployeePage
from overview_page import OverviewPage

class PMApp(tk.Tk):
    """
    PMApp là lớp kế thừa từ tk.Tk, đại diện cho ứng dụng quản lý dự án với giao diện người dùng chính.
    Attributes
    ----------
    frames : dict
        Lưu trữ các frame (giao diện con) của ứng dụng, mỗi frame tương ứng với một trang chức năng.
    Methods
    -------
    __init__():
        Khởi tạo cửa sổ chính, thiết lập tiêu đề, kích thước và tạo các frame cho từng trang chức năng.
    show_frame(cont):
        Hiển thị frame tương ứng với tham số cont (lớp frame), chuyển đổi giữa các trang giao diện.
    """
    def __init__(self):
        super().__init__()
        self.title("Project Management App")
        self.geometry("800x500")
        
        container = ttk.Frame(self)
        container.pack(fill='both', expand=True)

        self.frames = {}
        for F in (MainMenu, ProjectPage, TaskPage, EmployeePage, OverviewPage):
            if F is MainMenu:
                frame = F(container, self)  # MainMenu chỉ truyền 2 tham số
            else:
                frame = F(container, self, MainMenu)  # Các page khác truyền thêm class MainMenu
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame(MainMenu)
    
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()

class MainMenu(ttk.Frame):
    """
        MainMenu là một frame hiển thị menu điều hướng chính cho ứng dụng.
        Nó cung cấp các nút để chuyển đến các module khác nhau: Project, Task, Employee và Overview.
        Mỗi nút khi được nhấn sẽ gọi phương thức show_frame của controller để hiển thị trang tương ứng.
    Args:
        parent: Widget cha chứa frame này.
        controller: Đối tượng điều khiển dùng để chuyển đổi giữa các frame.
    Attributes:
        Không có thuộc tính riêng biệt ngoài các widget con được tạo trong __init__.
    """
    def __init__(self, parent, controller):
        super().__init__(parent)
        ttk.Label(self, text = "Select Module", font = ('Helvetica', 18)).pack(pady = 40)
        buttons = [
            ("Project", ProjectPage),
            ("Task", TaskPage),
            ("Employee", EmployeePage),
            ("Overview", OverviewPage)
        ]
        for text, page in buttons:
            ttk.Button(self,text = text, width = 20, command = lambda p=page: controller.show_frame(p)).pack(pady = 10)

if __name__ == "__main__":
    app = PMApp()
    app.mainloop()
