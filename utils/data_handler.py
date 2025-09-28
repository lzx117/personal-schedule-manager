# utils/data_handler.py
import json
import os
from config import DATA_FILE
from models.task_model import Task

class DataHandler:
    @staticmethod
    def load_tasks():
        """加载任务数据"""
        try:
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return [Task.from_dict(task_data) for task_data in data]
            return []
        except Exception as e:
            print(f"加载数据错误: {e}")
            return []
    
    @staticmethod
    def save_tasks(tasks):
        """保存任务数据"""
        try:
            with open(DATA_FILE, 'w', encoding='utf-8') as f:
                data = [task.to_dict() for task in tasks]
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存数据错误: {e}")
            return False
    
    @staticmethod
    def export_tasks(tasks, filename):
        """导出任务数据"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                data = [task.to_dict() for task in tasks]
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"导出数据错误: {e}")
            return False
