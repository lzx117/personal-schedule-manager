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
        """显示添加任务窗口 - 支持开始时间和结束时间"""
        add_window = ctk.CTkToplevel(self.root)
        add_window.title("添加新任务")
        add_window.geometry("500x750")  # 增加窗口高度以容纳结束时间
        add_window.grab_set()  # 模态窗口
        
        # 创建可滚动的主容器
        main_frame = ctk.CTkScrollableFrame(add_window)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 标题
        ctk.CTkLabel(main_frame, text="添加新任务", 
                    font=ctk.CTkFont(size=24, weight="bold")).pack(pady=15)
        
        # ========== 任务标题输入 ==========
        ctk.CTkLabel(main_frame, text="任务标题", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        title_entry = ctk.CTkEntry(main_frame, 
                                placeholder_text="输入任务标题...", 
                                height=40)
        title_entry.pack(fill="x", pady=5)
        
        # ========== 任务描述输入 ==========
        ctk.CTkLabel(main_frame, text="任务描述", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        desc_text = ctk.CTkTextbox(main_frame, height=100)
        desc_text.pack(fill="x", pady=5)
        
        # ========== 任务分类选择 ==========
        ctk.CTkLabel(main_frame, text="任务分类", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        category_var = ctk.StringVar(value=CATEGORIES[0])
        category_combo = ctk.CTkComboBox(main_frame, 
                                        values=CATEGORIES, 
                                        variable=category_var, 
                                        height=40)
        category_combo.pack(fill="x", pady=5)
        
        # ========== 日期和时间设置容器 ==========
        datetime_frame = ctk.CTkFrame(main_frame)
        datetime_frame.pack(fill="x", pady=15)
        
        # ---------- 日期选择 ----------
        if preset_date:
            default_date = preset_date.strftime("%Y-%m-%d")
        else:
            default_date = datetime.datetime.now().strftime("%Y-%m-%d")
        
        ctk.CTkLabel(datetime_frame, text="选择日期", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(10, 0))
        date_var = ctk.StringVar(value=default_date)
        date_entry = ctk.CTkEntry(datetime_frame, 
                                textvariable=date_var, 
                                height=40,
                                placeholder_text="格式: YYYY-MM-DD")
        date_entry.pack(fill="x", pady=5, padx=10)
        
        # ---------- 开始时间选择 ----------
        ctk.CTkLabel(datetime_frame, text="开始时间", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(15, 0))
        
        start_time_frame = ctk.CTkFrame(datetime_frame)
        start_time_frame.pack(fill="x", pady=5, padx=10)
        
        # 确定默认开始时间
        if preset_hour is not None:
            default_start_hour = f"{preset_hour:02d}"
        else:
            default_start_hour = f"{datetime.datetime.now().hour:02d}"
        
        start_hour_var = ctk.StringVar(value=default_start_hour)
        start_minute_var = ctk.StringVar(value="00")
        
        # 小时选择框
        ctk.CTkLabel(start_time_frame, text="小时:", 
                    font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 5))
        start_hour_combo = ctk.CTkComboBox(
            start_time_frame, 
            values=[f"{i:02d}" for i in range(24)], 
            variable=start_hour_var, 
            width=100,
            command=lambda x: update_end_time_default()  # 自动更新结束时间
        )
        start_hour_combo.pack(side="left", padx=5)
        
        ctk.CTkLabel(start_time_frame, text=":", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(side="left", padx=5)
        
        # 分钟选择框
        ctk.CTkLabel(start_time_frame, text="分钟:", 
                    font=ctk.CTkFont(size=12)).pack(side="left", padx=(5, 5))
        start_minute_combo = ctk.CTkComboBox(
            start_time_frame, 
            values=[f"{i:02d}" for i in range(0, 60, 15)],  # 15分钟间隔
            variable=start_minute_var, 
            width=100
        )
        start_minute_combo.pack(side="left", padx=5)
        
        # ---------- 结束时间选择 ----------
        ctk.CTkLabel(datetime_frame, text="结束时间", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(15, 0))
        
        end_time_frame = ctk.CTkFrame(datetime_frame)
        end_time_frame.pack(fill="x", pady=5, padx=10)
        
        # 默认结束时间比开始时间晚1小时
        default_end_hour = f"{(int(default_start_hour) + 1) % 24:02d}"
        end_hour_var = ctk.StringVar(value=default_end_hour)
        end_minute_var = ctk.StringVar(value="00")
        
        # 小时选择框
        ctk.CTkLabel(end_time_frame, text="小时:", 
                    font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 5))
        end_hour_combo = ctk.CTkComboBox(
            end_time_frame, 
            values=[f"{i:02d}" for i in range(24)], 
            variable=end_hour_var, 
            width=100
        )
        end_hour_combo.pack(side="left", padx=5)
        
        ctk.CTkLabel(end_time_frame, text=":", 
                    font=ctk.CTkFont(size=16, weight="bold")).pack(side="left", padx=5)
        
        # 分钟选择框
        ctk.CTkLabel(end_time_frame, text="分钟:", 
                    font=ctk.CTkFont(size=12)).pack(side="left", padx=(5, 5))
        end_minute_combo = ctk.CTkComboBox(
            end_time_frame, 
            values=[f"{i:02d}" for i in range(0, 60, 15)], 
            variable=end_minute_var, 
            width=100
        )
        end_minute_combo.pack(side="left", padx=5)
        
        # 自动更新结束时间的辅助函数
        def update_end_time_default():
            """当开始时间改变时，自动将结束时间设置为开始时间+1小时"""
            try:
                current_start_hour = int(start_hour_var.get())
                new_end_hour = (current_start_hour + 1) % 24
                end_hour_var.set(f"{new_end_hour:02d}")
            except:
                pass
        
        # 时间段持续时长显示
        duration_label = ctk.CTkLabel(datetime_frame, text="", 
                                    font=ctk.CTkFont(size=12),
                                    text_color="gray")
        duration_label.pack(anchor="w", pady=(5, 0), padx=10)
        
        def update_duration_display(*args):
            """实时更新任务持续时长显示"""
            try:
                start_time_str = f"{start_hour_var.get()}:{start_minute_var.get()}"
                end_time_str = f"{end_hour_var.get()}:{end_minute_var.get()}"
                
                start_dt = datetime.datetime.strptime(start_time_str, "%H:%M")
                end_dt = datetime.datetime.strptime(end_time_str, "%H:%M")
                
                # 如果结束时间小于开始时间，说明跨天了
                if end_dt <= start_dt:
                    end_dt += datetime.timedelta(days=1)
                
                duration = end_dt - start_dt
                hours = duration.seconds // 3600
                minutes = (duration.seconds % 3600) // 60
                
                if hours > 0 and minutes > 0:
                    duration_text = f"⏱ 任务持续时间: {hours}小时{minutes}分钟"
                elif hours > 0:
                    duration_text = f"⏱ 任务持续时间: {hours}小时"
                else:
                    duration_text = f"⏱ 任务持续时间: {minutes}分钟"
                
                duration_label.configure(text=duration_text)
            except:
                duration_label.configure(text="")
        
        # 绑定变量变化事件以实时更新持续时长
        start_hour_var.trace_add('write', update_duration_display)
        start_minute_var.trace_add('write', update_duration_display)
        end_hour_var.trace_add('write', update_duration_display)
        end_minute_var.trace_add('write', update_duration_display)
        
        # 初始化持续时长显示
        update_duration_display()
        
        # ========== 提醒设置 ==========
        ctk.CTkLabel(main_frame, text="提前提醒(分钟)", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(15, 0))
        remind_var = ctk.StringVar(value="15")
        remind_entry = ctk.CTkEntry(main_frame, 
                                textvariable=remind_var, 
                                height=40,
                                placeholder_text="默认提前15分钟")
        remind_entry.pack(fill="x", pady=5)
        
        # ========== 保存和取消按钮 ==========
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", pady=25)
        
        def save_task():
            """保存任务的回调函数"""
            # 验证标题
            if not title_entry.get().strip():
                messagebox.showwarning("警告", "请输入任务标题")
                return
            
            # 获取时间值
            start_time = f"{start_hour_var.get()}:{start_minute_var.get()}"
            end_time = f"{end_hour_var.get()}:{end_minute_var.get()}"
            
            # 验证时间合理性
            try:
                start_dt = datetime.datetime.strptime(start_time, "%H:%M")
                end_dt = datetime.datetime.strptime(end_time, "%H:%M")
                
                # 如果结束时间早于或等于开始时间，提示错误
                if end_dt <= start_dt:
                    # 检查是否跨天
                    result = messagebox.askyesno(
                        "跨天任务确认", 
                        "结束时间早于开始时间，是否创建跨天任务？\n\n"
                        f"开始: {start_time}\n结束: {end_time} (次日)"
                    )
                    if not result:
                        return
            except Exception as e:
                messagebox.showwarning("警告", f"时间格式不正确: {str(e)}")
                return
            
            # 验证日期格式
            try:
                datetime.datetime.strptime(date_var.get(), "%Y-%m-%d")
            except:
                messagebox.showwarning("警告", "日期格式不正确，请使用 YYYY-MM-DD 格式")
                return
            
            # 验证提醒时间
            try:
                remind_minutes = int(remind_var.get() or 15)
                if remind_minutes < 0:
                    messagebox.showwarning("警告", "提醒时间不能为负数")
                    return
            except:
                messagebox.showwarning("警告", "提醒时间必须是数字")
                return
            
            # 创建新任务对象
            new_task = Task(
                task_id=len(self.task_controller.tasks) + 1,
                title=title_entry.get().strip(),
                description=desc_text.get("1.0", "end-1c").strip(),
                category=category_var.get(),
                date=date_var.get(),
                start_time=start_time,
                end_time=end_time,
                remind_minutes=remind_minutes
            )
            
            # 保存任务
            if self.task_controller.add_task(new_task):
                # 刷新所有视图
                self.week_view.update_display()
                self.task_list_view.refresh()
                
                # 关闭窗口
                add_window.destroy()
                
                # 显示成功消息
                messagebox.showinfo("成功", "任务添加成功！")
            else:
                messagebox.showerror("错误", "任务保存失败，请重试")
        
        # 保存按钮
        ctk.CTkButton(
            button_frame, 
            text="保存任务", 
            command=save_task,
            height=45, 
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#28a745", 
            hover_color="#218838"
        ).pack(side="left", fill="x", expand=True, padx=5)
        
        # 取消按钮
        ctk.CTkButton(
            button_frame, 
            text="取消", 
            command=add_window.destroy,
            height=45, 
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#dc3545", 
            hover_color="#c82333"
        ).pack(side="right", fill="x", expand=True, padx=5)
        
        # 设置焦点到标题输入框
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
