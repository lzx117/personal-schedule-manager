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
    
    def get_tasks_in_time_range(self, date, start_hour, end_hour):
        """获取指定时间范围内的任务"""
        date_str = date.strftime("%Y-%m-%d") if hasattr(date, 'strftime') else date
        tasks_in_range = []
        
        for task in self.tasks:
            if task.date == date_str:
                try:
                    task_start_hour = int(task.start_time.split(':')[0])
                    task_start_minute = int(task.start_time.split(':')[1])
                    task_start_decimal = task_start_hour + task_start_minute / 60
                    
                    if task.end_time:
                        task_end_hour = int(task.end_time.split(':')[0])
                        task_end_minute = int(task.end_time.split(':')[1])
                        task_end_decimal = task_end_hour + task_end_minute / 60
                    else:
                        task_end_decimal = task_start_decimal + 1
                    
                    # 检查任务时间段是否与查询范围重叠
                    if (task_start_decimal < end_hour and task_end_decimal > start_hour):
                        tasks_in_range.append(task)
                except:
                    # 兼容旧格式
                    if hasattr(task, 'time'):
                        task_hour = int(task.time.split(':')[0])
                        if start_hour <= task_hour < end_hour:
                            tasks_in_range.append(task)
        
        return sorted(tasks_in_range, key=lambda x: x.start_time)

    
    def clear_all_tasks(self):
        """清空所有任务"""
        self.tasks = []
        return self.save_tasks()
    
    def export_tasks(self, filename):
        """导出任务"""
        return DataHandler.export_tasks(self.tasks, filename)
