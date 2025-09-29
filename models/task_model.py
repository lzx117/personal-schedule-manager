# models/task_model.py
import datetime

class Task:
    def __init__(self, task_id, title, description="", category="其他", 
                 date="", start_time="", end_time="", remind_minutes=15):
        self.id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.date = date
        self.start_time = start_time  # 开始时间
        self.end_time = end_time      # 结束时间
        self.remind_minutes = remind_minutes
        self.created_at = datetime.datetime.now().isoformat()
        
        # 保持向后兼容
        self.time = start_time  # 为了兼容现有代码
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'date': self.date,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'remind_minutes': self.remind_minutes,
            'created_at': self.created_at,
            # 兼容性字段
            'time': self.start_time
        }
    
    @staticmethod
    def from_dict(data):
        # 兼容旧数据格式
        start_time = data.get('start_time', data.get('time', ''))
        end_time = data.get('end_time', '')
        
        task = Task(
            data.get('id'),
            data.get('title'),
            data.get('description', ''),
            data.get('category', '其他'),
            data.get('date'),
            start_time,
            end_time,
            data.get('remind_minutes', 15)
        )
        task.created_at = data.get('created_at', datetime.datetime.now().isoformat())
        return task
    
    def get_duration_hours(self):
        """获取任务持续时间（小时）"""
        if not self.start_time or not self.end_time:
            return 1  # 默认1小时
        
        try:
            start = datetime.datetime.strptime(self.start_time, "%H:%M")
            end = datetime.datetime.strptime(self.end_time, "%H:%M")
            duration = (end - start).seconds / 3600
            return max(duration, 0.25)  # 最少15分钟
        except:
            return 1

