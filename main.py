# main.py
import customtkinter as ctk
from tkinter import messagebox
import datetime

from config import *
from controllers.task_controller import TaskController
from models.task_model import Task
from views.week_view import WeekView
from views.task_list_view import TaskListView
from views.settings_view import SettingsView
from views.pomodoro_view import PomodoroView
from utils.reminder import ReminderManager

ctk.set_appearance_mode(APPEARANCE_MODE)
ctk.set_default_color_theme(COLOR_THEME)

class ScheduleManagerApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title(APP_NAME)
        self.root.geometry(WINDOW_SIZE)
        
        self.task_controller = TaskController()
        self.reminder_manager = ReminderManager(self.task_controller)
        
        self.create_ui()
        self.reminder_manager.start()
    
    def create_ui(self):
        main_container = ctk.CTkFrame(self.root)
        main_container.pack(fill="both", expand=True, padx=15, pady=15)
        
        self.tabview = ctk.CTkTabview(main_container)
        self.tabview.pack(fill="both", expand=True)
        
        self.tabview.add("周视图")
        self.tabview.add("任务列表")
        self.tabview.add("设置")
        
        self.week_view = WeekView(
            self.tabview.tab("周视图"),
            self.task_controller,
            self.show_add_task_window,
            self.edit_time_slot
        )
        
        self.task_list_view = TaskListView(
            self.tabview.tab("任务列表"),
            self.task_controller,
            self.edit_task,
            self.delete_task
        )
        
        self.settings_view = SettingsView(
            self.tabview.tab("设置"),
            self.task_controller
        )
        
        # 添加番茄钟按钮
        self.add_pomodoro_button()
    
    def add_pomodoro_button(self):
        week_tab = self.tabview.tab("周视图")
        for widget in week_tab.winfo_children():
            if isinstance(widget, ctk.CTkFrame):
                for child in widget.winfo_children():
                    if isinstance(child, ctk.CTkFrame):
                        for btn_frame_child in child.winfo_children():
                            if isinstance(btn_frame_child, ctk.CTkFrame):
                                ctk.CTkButton(
                                    btn_frame_child, 
                                    text="番茄钟",
                                    command=self.open_pomodoro,
                                    width=80, 
                                    height=30,
                                    fg_color="#dc3545"
                                ).pack(side="left", padx=3)
                                break
                        break
                break
    
    def show_add_task_window(self, preset_date=None, preset_hour=None):
        add_window = ctk.CTkToplevel(self.root)
        add_window.title("添加新任务")
        add_window.geometry("500x650")
        add_window.grab_set()
        
        main_frame = ctk.CTkScrollableFrame(add_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text="添加新任务", 
                    font=ctk.CTkFont(size=24, weight="bold")).pack(pady=15)
        
        ctk.CTkLabel(main_frame, text="任务标题", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        title_entry = ctk.CTkEntry(main_frame, placeholder_text="输入任务标题...", 
                                  height=40)
        title_entry.pack(fill="x", pady=5)
        
        ctk.CTkLabel(main_frame, text="任务描述", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        desc_text = ctk.CTkTextbox(main_frame, height=100)
        desc_text.pack(fill="x", pady=5)
        
        ctk.CTkLabel(main_frame, text="任务分类", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        category_var = ctk.StringVar(value=CATEGORIES[0])
        category_combo = ctk.CTkComboBox(main_frame, values=CATEGORIES, 
                                        variable=category_var, height=40)
        category_combo.pack(fill="x", pady=5)
        
        datetime_frame = ctk.CTkFrame(main_frame)
        datetime_frame.pack(fill="x", pady=15)
        
        if preset_date:
            default_date = preset_date.strftime("%Y-%m-%d")
        else:
            default_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        ctk.CTkLabel(datetime_frame, text="选择日期", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        date_var = ctk.StringVar(value=default_date)
        date_entry = ctk.CTkEntry(datetime_frame, textvariable=date_var, height=40)
        date_entry.pack(fill="x", pady=5, padx=10)
        
        ctk.CTkLabel(datetime_frame, text="选择时间", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        time_frame = ctk.CTkFrame(datetime_frame)
        time_frame.pack(fill="x", pady=5, padx=10)
        
        if preset_hour is not None:
            default_hour = f"{preset_hour:02d}"
        else:
            default_hour = f"{datetime.datetime.now().hour:02d}"
        
        hour_var = ctk.StringVar(value=default_hour)
        minute_var = ctk.StringVar(value="00")
        
        hour_combo = ctk.CTkComboBox(time_frame, 
                                    values=[f"{i:02d}" for i in range(24)], 
                                    variable=hour_var, width=100)
        hour_combo.pack(side="left", padx=10)
        
        ctk.CTkLabel(time_frame, text=":", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(side="left", padx=5)
        
        minute_combo = ctk.CTkComboBox(time_frame, 
                                      values=[f"{i:02d}" for i in range(0, 60, 15)], 
                                      variable=minute_var, width=100)
        minute_combo.pack(side="left", padx=10)
        
        ctk.CTkLabel(main_frame, text="提前提醒(分钟)", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(15, 0))
        remind_var = ctk.StringVar(value="15")
        remind_entry = ctk.CTkEntry(main_frame, textvariable=remind_var, height=40)
        remind_entry.pack(fill="x", pady=5)
        
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", pady=25)
        
        def save_task():
            if not title_entry.get().strip():
                messagebox.showwarning("警告", "请输入任务标题")
                return
            
            new_task = Task(
                len(self.task_controller.tasks) + 1,
                title_entry.get().strip(),
                desc_text.get("1.0", "end-1c").strip(),
                category_var.get(),
                date_var.get(),
                f"{hour_var.get()}:{minute_var.get()}",
                int(remind_var.get() or 15)
            )
            
            if self.task_controller.add_task(new_task):
                self.week_view.update_display()
                self.task_list_view.refresh()
                add_window.destroy()
                messagebox.showinfo("成功", "任务添加成功！")
        
        ctk.CTkButton(button_frame, text="保存任务", command=save_task,
                     height=45, font=ctk.CTkFont(size=16, weight="bold"),
                     fg_color="#28a745", hover_color="#218838").pack(
                         side="left", fill="x", expand=True, padx=5)
        
        ctk.CTkButton(button_frame, text="取消", command=add_window.destroy,
                     height=45, font=ctk.CTkFont(size=16, weight="bold"),
                     fg_color="#dc3545", hover_color="#c82333").pack(
                         side="right", fill="x", expand=True, padx=5)
        
        title_entry.focus()
    
    def edit_time_slot(self, date, hour):
        tasks = self.task_controller.get_tasks_by_hour(date, hour)
        if tasks:
            self.edit_task(tasks[0])
        else:
            self.show_add_task_window(date, hour)
    
    def edit_task(self, task):
        # 类似添加任务窗口，但预填充数据
        # 简化起见，这里直接调用添加窗口
        self.show_add_task_window()
    
    def delete_task(self, task):
        if messagebox.askyesno("确认删除", f"确定要删除任务 '{task.title}' 吗？"):
            if self.task_controller.delete_task(task):
                self.week_view.update_display()
                self.task_list_view.refresh()
                messagebox.showinfo("成功", "任务删除成功")
    
    def open_pomodoro(self):
        pomodoro_window = ctk.CTkToplevel(self.root)
        pomodoro_window.title("番茄工作法")
        pomodoro_window.geometry("400x500")
        pomodoro_window.grab_set()
        
        PomodoroView(pomodoro_window)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ScheduleManagerApp()
    app.run()
