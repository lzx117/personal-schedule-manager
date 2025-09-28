# controllers/task_controller.py
from utils.data_handler import DataHandler

class TaskController:
    def __init__(self):
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """加载任务"""
        self.tasks = DataHandler.load_tasks()
    
    def save_tasks(self):
        """保存任务"""
        return DataHandler.save_tasks(self.tasks)
    
    def add_task(self, task):
        """添加任务"""
        self.tasks.append(task)
        return self.save_tasks()
    
    def update_task(self, task):
        """更新任务"""
        for i, t in enumerate(self.tasks):
            if t.id == task.id:
                self.tasks[i] = task
                return self.save_tasks()
        return False
    
    def delete_task(self, task):
        """删除任务"""
        if task in self.tasks:
            self.tasks.remove(task)
            return self.save_tasks()
        return False
    
    def get_tasks_by_date(self, date_str):
        """获取指定日期的任务"""
        return [task for task in self.tasks if task.date == date_str]
    
    def get_tasks_by_hour(self, date, hour):
        """获取指定日期和小时的任务"""
        date_str = date.strftime("%Y-%m-%d")
        tasks_for_hour = []
        
        for task in self.tasks:
            if task.date == date_str:
                task_hour = int(task.time.split(':')[0])
                if task_hour == hour:
                    tasks_for_hour.append(task)
        
        return sorted(tasks_for_hour, key=lambda x: x.time)
    
    def clear_all_tasks(self):
        """清空所有任务"""
        self.tasks = []
        return self.save_tasks()
    
    def export_tasks(self, filename):
        """导出任务"""
        return DataHandler.export_tasks(self.tasks, filename)
