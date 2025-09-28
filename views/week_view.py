# views/week_view.py
import customtkinter as ctk
import datetime
from config import TIME_SLOTS, COLORS

class WeekView:
    def __init__(self, parent, task_controller, on_add_task, on_edit_slot):
        self.parent = parent
        self.task_controller = task_controller
        self.on_add_task = on_add_task
        self.on_edit_slot = on_edit_slot
        self.current_week = datetime.datetime.now()
        self.hover_states = {}
        
        self.create_ui()
    
    def create_ui(self):
        """创建界面"""
        # 控制区
        control_frame = ctk.CTkFrame(self.parent, height=70)
        control_frame.pack(fill="x", padx=10, pady=(10, 5))
        control_frame.pack_propagate(False)
        
        # 导航按钮
        nav_frame = ctk.CTkFrame(control_frame)
        nav_frame.pack(side="left", padx=10, pady=10)
        
        ctk.CTkButton(nav_frame, text="← 上一周", command=self.prev_week,
                     width=90, height=30).pack(side="left", padx=3)
        ctk.CTkButton(nav_frame, text="今天", command=self.goto_today,
                     width=70, height=30).pack(side="left", padx=3)
        ctk.CTkButton(nav_frame, text="下一周 →", command=self.next_week,
                     width=90, height=30).pack(side="left", padx=3)
        
        # 周标签
        self.week_label = ctk.CTkLabel(control_frame, text="", 
                                      font=ctk.CTkFont(size=16, weight="bold"))
        self.week_label.pack(side="left", padx=20)
        
        # 功能按钮
        button_frame = ctk.CTkFrame(control_frame)
        button_frame.pack(side="right", padx=10, pady=10)
        
        ctk.CTkButton(button_frame, text="添加任务", 
                     command=lambda: self.on_add_task(None, None),
                     width=100, height=30, fg_color="#28a745").pack(side="left", padx=3)
        
        # 表格容器
        self.schedule_frame = ctk.CTkFrame(self.parent)
        self.schedule_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.update_display()
    
    def update_display(self):
        """更新显示"""
        for widget in self.schedule_frame.winfo_children():
            widget.destroy()
        
        self.hover_states = {}
        
        week_start = self.current_week - datetime.timedelta(days=self.current_week.weekday())
        week_dates = [week_start + datetime.timedelta(days=i) for i in range(7)]
        
        week_str = f"第{week_start.isocalendar()[1]}周 ({week_start.strftime('%m月%d日')} - {week_dates[6].strftime('%m月%d日')})"
        self.week_label.configure(text=week_str)
        
        # 配置grid
        for i in range(8):
            self.schedule_frame.grid_columnconfigure(i, weight=1)
        
        total_rows = len(TIME_SLOTS) + 1
        for i in range(total_rows):
            self.schedule_frame.grid_rowconfigure(i, weight=1)
        
        # 时间列标题
        time_header = ctk.CTkLabel(self.schedule_frame, text="时间", 
                                  font=ctk.CTkFont(size=12, weight="bold"))
        time_header.grid(row=0, column=0, padx=1, pady=1, sticky="nsew")
        
        # 日期列标题
        weekdays = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
        for i, (date, weekday) in enumerate(zip(week_dates, weekdays)):
            date_str = f"{date.month}月{date.day}日\n{weekday}"
            is_today = date.date() == datetime.datetime.now().date()
            text_color = "white" if not is_today else "#FFD700"
            
            date_header = ctk.CTkLabel(self.schedule_frame, text=date_str,
                                      font=ctk.CTkFont(size=11, weight="bold"),
                                      text_color=text_color)
            date_header.grid(row=0, column=i+1, padx=1, pady=1, sticky="nsew")
        
        # 创建时间行
        for row_idx, time_slot in enumerate(TIME_SLOTS, 1):
            hour = int(time_slot.split(':')[0])
            
            time_label = ctk.CTkLabel(self.schedule_frame, text=time_slot,
                                     font=ctk.CTkFont(size=10))
            time_label.grid(row=row_idx, column=0, padx=1, pady=1, sticky="nsew")
            
            for day in range(7):
                current_date = week_dates[day]
                tasks_in_hour = self.task_controller.get_tasks_by_hour(current_date, hour)
                
                cell_frame = ctk.CTkFrame(self.schedule_frame, corner_radius=3)
                cell_frame.grid(row=row_idx, column=day+1, padx=1, pady=1, sticky="nsew")
                
                if tasks_in_hour:
                    task_text = tasks_in_hour[0].title[:12] + "..." if len(tasks_in_hour[0].title) > 12 else tasks_in_hour[0].title
                    if len(tasks_in_hour) > 1:
                        task_text += f"\n+{len(tasks_in_hour)-1}项"
                    
                    bg_color = COLORS.get(tasks_in_hour[0].category, "#2B2B2B")
                    
                    task_label = ctk.CTkLabel(cell_frame, text=task_text,
                                            font=ctk.CTkFont(size=8),
                                            fg_color=bg_color, corner_radius=3)
                    task_label.pack(fill="both", expand=True, padx=1, pady=1)
                    task_label.bind("<Button-1>", 
                                  lambda e, d=current_date, h=hour: self.on_edit_slot(d, h))
                else:
                    self._create_empty_cell(cell_frame, current_date, hour, f"{row_idx}_{day+1}")
    
    def _create_empty_cell(self, cell_frame, date, hour, cell_key):
        """创建空单元格"""
        base_label = ctk.CTkLabel(cell_frame, text="", fg_color="transparent")
        base_label.pack(fill="both", expand=True)
        
        add_button = ctk.CTkButton(cell_frame, text="+",
                                 font=ctk.CTkFont(size=12, weight="bold"),
                                 width=25, height=20, fg_color="#28a745",
                                 corner_radius=3,
                                 command=lambda: self.on_add_task(date, hour))
        
        self.hover_states[cell_key] = {
            'button': add_button, 'base': base_label,
            'visible': False, 'hover_timer': None
        }
        
        def on_enter(event):
            state = self.hover_states.get(cell_key)
            if state and not state['visible']:
                if state['hover_timer']:
                    self.parent.after_cancel(state['hover_timer'])
                    state['hover_timer'] = None
                state['button'].place(relx=0.5, rely=0.5, anchor="center")
                state['visible'] = True
        
        def on_leave(event):
            state = self.hover_states.get(cell_key)
            if state and state['visible']:
                def hide_button():
                    if cell_key in self.hover_states:
                        self.hover_states[cell_key]['button'].place_forget()
                        self.hover_states[cell_key]['visible'] = False
                        self.hover_states[cell_key]['hover_timer'] = None
                state['hover_timer'] = self.parent.after(200, hide_button)
        
        base_label.bind("<Enter>", on_enter)
        base_label.bind("<Leave>", on_leave)
        add_button.bind("<Enter>", lambda e: on_enter(e))
        add_button.bind("<Leave>", lambda e: on_leave(e))
    
    def prev_week(self):
        self.current_week -= datetime.timedelta(days=7)
        self.update_display()
    
    def next_week(self):
        self.current_week += datetime.timedelta(days=7)
        self.update_display()
    
    def goto_today(self):
        self.current_week = datetime.datetime.now()
        self.update_display()
