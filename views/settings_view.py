# views/settings_view.py
import customtkinter as ctk
from tkinter import messagebox

class SettingsView:
    def __init__(self, parent, task_controller):
        self.parent = parent
        self.task_controller = task_controller
        self.create_ui()
    
    def create_ui(self):
        """创建界面"""
        # 主题设置
        theme_frame = ctk.CTkFrame(self.parent)
        theme_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(theme_frame, text="外观设置", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)
        
        mode_frame = ctk.CTkFrame(theme_frame)
        mode_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(mode_frame, text="主题模式:", 
                    font=ctk.CTkFont(size=14)).pack(side="left", padx=10)
        self.mode_var = ctk.StringVar(value="dark")
        mode_menu = ctk.CTkOptionMenu(mode_frame, values=["dark", "light"],
                                     variable=self.mode_var,
                                     command=self.change_appearance_mode)
        mode_menu.pack(side="left", padx=10)
        
        # 数据管理
        data_frame = ctk.CTkFrame(self.parent)
        data_frame.pack(fill="x", padx=20, pady=20)
        
        ctk.CTkLabel(data_frame, text="数据管理", 
                    font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)
        
        data_button_frame = ctk.CTkFrame(data_frame)
        data_button_frame.pack(pady=10)
        
        ctk.CTkButton(data_button_frame, text="清空所有数据", 
                     command=self.clear_all_data,
                     fg_color="#dc3545", 
                     hover_color="#c82333").pack(side="left", padx=10)
        
        ctk.CTkButton(data_button_frame, text="导出数据", 
                     command=self.export_data).pack(side="left", padx=10)
    
    def change_appearance_mode(self, new_mode):
        ctk.set_appearance_mode(new_mode)
    
    def clear_all_data(self):
        if messagebox.askyesno("确认", "确定要清空所有任务数据吗？此操作不可恢复！"):
            if self.task_controller.clear_all_tasks():
                messagebox.showinfo("成功", "所有数据已清空")
    
    def export_data(self):
        import datetime
        filename = f"schedule_export_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        if self.task_controller.export_tasks(filename):
            messagebox.showinfo("成功", f"数据已导出到: {filename}")
        else:
            messagebox.showerror("错误", "导出失败")
