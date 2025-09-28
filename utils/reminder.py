# utils/reminder.py
import threading
import time
import datetime
import winsound
from tkinter import messagebox

class ReminderManager:
    def __init__(self, task_controller):
        self.task_controller = task_controller
        self.running = False
    
    def start(self):
        """启动提醒检查线程"""
        if not self.running:
            self.running = True
            reminder_thread = threading.Thread(target=self._check_reminders, daemon=True)
            reminder_thread.start()
    
    def stop(self):
        """停止提醒"""
        self.running = False
    
    def _check_reminders(self):
        """检查提醒"""
        while self.running:
            try:
                now = datetime.datetime.now()
                current_date = now.strftime("%Y-%m-%d")
                
                for task in self.task_controller.tasks:
                    if task.date == current_date:
                        task_time = datetime.datetime.strptime(
                            f"{task.date} {task.time}", "%Y-%m-%d %H:%M"
                        )
                        remind_time = task_time - datetime.timedelta(
                            minutes=task.remind_minutes
                        )
                        
                        if abs((now - remind_time).total_seconds()) < 60:
                            self._show_reminder(task)
                
                time.sleep(60)
            except Exception as e:
                print(f"提醒检查错误: {e}")
                time.sleep(60)
    
    def _show_reminder(self, task):
        """显示任务提醒"""
        try:
            winsound.MessageBeep(winsound.MB_ICONINFORMATION)
        except:
            pass
        
        reminder_msg = f"任务提醒\n\n{task.title}\n⏰ {task.time}\n📂 {task.category}"
        if task.description:
            reminder_msg += f"\n📝 {task.description[:50]}..."
        
        messagebox.showinfo("任务提醒", reminder_msg)
