# views/task_list_view.py
import customtkinter as ctk
import datetime
from config import CATEGORIES, COLORS

class TaskListView:
    def __init__(self, parent, task_controller, on_edit_task, on_delete_task):
        self.parent = parent
        self.task_controller = task_controller
        self.on_edit_task = on_edit_task
        self.on_delete_task = on_delete_task
        
        self.create_ui()
    
    def create_ui(self):
        """创建界面"""
        # 筛选区
        filter_frame = ctk.CTkFrame(self.parent)
        filter_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(filter_frame, text="分类筛选:", 
                    font=ctk.CTkFont(size=14)).pack(side="left", padx=10)
        self.category_filter = ctk.CTkComboBox(filter_frame, 
                                              values=["全部"] + CATEGORIES,
                                              command=self.refresh)
        self.category_filter.pack(side="left", padx=10)
        
        ctk.CTkButton(filter_frame, text="刷新", command=self.refresh,
                     width=80, height=30).pack(side="right", padx=10)
        
        # 任务列表
        self.task_listbox = ctk.CTkScrollableFrame(self.parent)
        self.task_listbox.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.refresh()
    
    def refresh(self, *args):
        """刷新显示"""
        for widget in self.task_listbox.winfo_children():
            widget.destroy()
        
        selected_category = getattr(self.category_filter, '_current_value', '全部')
        today = datetime.datetime.now()
        
        for i in range(7):
            date = today + datetime.timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            day_name = ["今天", "明天", "后天"][i] if i < 3 else date.strftime("%m月%d日")
            
            daily_tasks = self.task_controller.get_tasks_by_date(date_str)
            
            if selected_category != '全部':
                daily_tasks = [task for task in daily_tasks 
                             if task.category == selected_category]
            
            if daily_tasks or i == 0:
                date_label = ctk.CTkLabel(self.task_listbox, 
                                         text=f"{day_name} ({date.strftime('%m月%d日')})",
                                         font=ctk.CTkFont(size=16, weight="bold"))
                date_label.pack(fill="x", pady=(10, 5))
                
                if not daily_tasks:
                    no_task_label = ctk.CTkLabel(self.task_listbox, text="暂无任务",
                                                text_color="gray", 
                                                font=ctk.CTkFont(size=12))
                    no_task_label.pack(fill="x", padx=20, pady=2)
                else:
                    daily_tasks.sort(key=lambda x: x.time)
                    
                    for task in daily_tasks:
                        self._create_task_item(task)
    
    def _create_task_item(self, task):
        """创建任务项"""
        task_frame = ctk.CTkFrame(self.task_listbox)
        task_frame.pack(fill="x", padx=10, pady=3)
        
        color_bar = ctk.CTkFrame(task_frame, 
                               fg_color=COLORS.get(task.category, "#2B2B2B"),
                               width=5)
        color_bar.pack(side="left", fill="y", padx=(5, 10))
        
        info_frame = ctk.CTkFrame(task_frame)
        info_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        title_label = ctk.CTkLabel(info_frame, text=task.title,
                                  font=ctk.CTkFont(size=14, weight="bold"))
        title_label.pack(anchor="w", padx=10, pady=(5, 0))
        
        meta_text = f"⏰ {task.time} | 📂 {task.category}"
        meta_label = ctk.CTkLabel(info_frame, text=meta_text,
                                 font=ctk.CTkFont(size=11), text_color="gray")
        meta_label.pack(anchor="w", padx=10)
        
        if task.description and task.description.strip():
            desc_text = task.description[:80] + "..." if len(task.description) > 80 else task.description
            desc_label = ctk.CTkLabel(info_frame, text=desc_text,
                                     font=ctk.CTkFont(size=10), 
                                     text_color="lightgray")
            desc_label.pack(anchor="w", padx=10, pady=(0, 5))
        
        button_frame = ctk.CTkFrame(task_frame)
        button_frame.pack(side="right", padx=5, pady=5)
        
        edit_btn = ctk.CTkButton(button_frame, text="编辑", width=60, height=25,
                               font=ctk.CTkFont(size=10),
                               command=lambda: self.on_edit_task(task))
        edit_btn.pack(side="top", pady=1)
        
        delete_btn = ctk.CTkButton(button_frame, text="删除", width=60, height=25,
                                  font=ctk.CTkFont(size=10),
                                  fg_color="#dc3545", hover_color="#c82333",
                                  command=lambda: self.on_delete_task(task))
        delete_btn.pack(side="top", pady=1)
