# config.py
import os

# 应用配置
APP_NAME = "现代日程管理器"
APP_VERSION = "1.0.1"
WINDOW_SIZE = "1600x900"

# 数据文件
DATA_DIR = os.path.join(os.path.expanduser("~"), ".schedule_manager")
DATA_FILE = os.path.join(DATA_DIR, "schedule_data.json")

# 确保数据目录存在
os.makedirs(DATA_DIR, exist_ok=True)

# 任务分类
CATEGORIES = ["学习", "项目", "锻炼", "生活", "其他"]

# 分类颜色
COLORS = {
    "学习": "#FF6B6B",
    "项目": "#4ECDC4", 
    "锻炼": "#45B7D1",
    "生活": "#96CEB4",
    "其他": "#FECA57"
}

# 时间设置
TIME_SLOTS = [
    "07:00", "08:00", "09:00", "10:00", "11:00",
    "12:00", "13:00", "14:00", "15:00", "16:00", "17:00",
    "18:00", "19:00", "20:00", "21:00", "22:00", "23:00","24:00"
]

# 主题设置
APPEARANCE_MODE = "dark"
COLOR_THEME = "blue"
