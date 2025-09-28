# models/task_model.py
import datetime

class Task:
    def __init__(self, task_id, title, description="", category="其他", 
                 date="", time="", remind_minutes=15):
        self.id = task_id
        self.title = title
        self.description = description
        self.category = category
        self.date = date
        self.time = time
        self.remind_minutes = remind_minutes
        self.created_at = datetime.datetime.now().isoformat()
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'date': self.date,
            'time': self.time,
            'remind_minutes': self.remind_minutes,
            'created_at': self.created_at
        }
    
    @staticmethod
    def from_dict(data):
        task = Task(
            data.get('id'),
            data.get('title'),
            data.get('description', ''),
            data.get('category', '其他'),
            data.get('date'),
            data.get('time'),
            data.get('remind_minutes', 15)
        )
        task.created_at = data.get('created_at', datetime.datetime.now().isoformat())
        return task
