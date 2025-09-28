# views/pomodoro_view.py
import customtkinter as ctk
import winsound
from tkinter import messagebox

class PomodoroView:
    def __init__(self, parent):
        self.parent = parent
        self.pomodoro_time = 25 * 60
        self.pomodoro_running = False
        self.create_ui()
    
    def create_ui(self):
        """创建界面"""
        main_frame = ctk.CTkFrame(self.parent)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(main_frame, text="番茄工作法", 
                                  font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(pady=20)
        
        self.time_display = ctk.CTkLabel(main_frame, text="25:00", 
                                        font=ctk.CTkFont(size=48, weight="bold"),
                                        text_color="#FF6B6B")
        self.time_display.pack(pady=30)
        
        self.status_label = ctk.CTkLabel(main_frame, text="准备开始工作", 
                                        font=ctk.CTkFont(size=16))
        self.status_label.pack(pady=10)
        
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(pady=20)
        
        self.start_button = ctk.CTkButton(button_frame, text="开始", 
                                         command=self.toggle_pomodoro,
                                         width=120, height=40,
                                         fg_color="#28a745")
        self.start_button.pack(side="left", padx=10)
        
        reset_button = ctk.CTkButton(button_frame, text="重置", 
                                    command=self.reset_pomodoro,
                                    width=120, height=40,
                                    fg_color="#dc3545")
        reset_button.pack(side="left", padx=10)
        
        setting_frame = ctk.CTkFrame(main_frame)
        setting_frame.pack(fill="x", pady=20, padx=20)
        
        ctk.CTkLabel(setting_frame, text="工作时间(分钟):", 
                    font=ctk.CTkFont(size=14)).pack(anchor="w", pady=5)
        self.work_time_var = ctk.StringVar(value="25")
        work_time_entry = ctk.CTkEntry(setting_frame, 
                                       textvariable=self.work_time_var, width=100)
        work_time_entry.pack(pady=5)
        
        self.update_display()
    
    def toggle_pomodoro(self):
        if self.pomodoro_running:
            self.pomodoro_running = False
            self.start_button.configure(text="开始", fg_color="#28a745")
            self.status_label.configure(text="已暂停")
        else:
            self.pomodoro_running = True
            self.start_button.configure(text="暂停", fg_color="#ffc107")
            self.status_label.configure(text="专注工作中...")
    
    def reset_pomodoro(self):
        self.pomodoro_running = False
        self.pomodoro_time = int(self.work_time_var.get()) * 60
        self.start_button.configure(text="开始", fg_color="#28a745")
        self.status_label.configure(text="准备开始工作")
    
    def update_display(self):
        if self.parent.winfo_exists():
            if self.pomodoro_running and self.pomodoro_time > 0:
                self.pomodoro_time -= 1
                
                if self.pomodoro_time == 0:
                    self.pomodoro_running = False
                    self.start_button.configure(text="开始", fg_color="#28a745")
                    self.status_label.configure(text="时间到！休息一下")
                    try:
                        winsound.MessageBeep(winsound.MB_ICONHAND)
                    except:
                        pass
                    messagebox.showinfo("提醒", "番茄钟时间到了！该休息一下了")
            
            minutes = self.pomodoro_time // 60
            seconds = self.pomodoro_time % 60
            self.time_display.configure(text=f"{minutes:02d}:{seconds:02d}")
            
            self.parent.after(1000, self.update_display)
