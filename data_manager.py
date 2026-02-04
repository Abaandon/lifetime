# data_manager.py
import pandas as pd
import os
from datetime import datetime
import config # 导入刚才的配置

DATA_FILE = "life_data.csv"

def init_db():
    """初始化数据库文件"""
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=["Date", "Dimension", "Domain", "Item", "Minutes", "Shares", "Note"])
        df.to_csv(DATA_FILE, index=False)

def load_data():
    """读取数据"""
    init_db()
    return pd.read_csv(DATA_FILE)

def save_entry(dimension, domain, item, minutes, note):
    """保存一条打卡记录"""
    df = load_data()
    shares = minutes / config.MINUTES_PER_SHARE
    
    new_entry = pd.DataFrame({
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Dimension": [dimension], # 比如 Vector
        "Domain": [domain],       # 比如 身体
        "Item": [item],           # 比如 跑步
        "Minutes": [minutes],
        "Shares": [shares],
        "Note": [note]
    })
    
    # 拼接到原数据并保存
    new_df = pd.concat([df, new_entry], ignore_index=True)
    new_df.to_csv(DATA_FILE, index=False)
    return shares
    