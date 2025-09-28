# build_app.py
import os
import sys

# 安装pyinstaller
os.system("pip install pyinstaller")

# 打包命令
command = """
pyinstaller --name="日程管理器" ^
--windowed ^
--onefile ^
--add-data "config.py;." ^
--hidden-import=customtkinter ^
--hidden-import=tkinter ^
--icon=icon.ico ^
main.py
"""

os.system(command)
