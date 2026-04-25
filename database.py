import sqlite3
import os
from datetime import datetime

DATABASE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sports_meeting.db')

def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_connection()
    cursor = conn.cursor()
    
    # 创建班级表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS classes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            class_name TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 创建学生表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            class_id INTEGER NOT NULL,
            gender TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (class_id) REFERENCES classes (id)
        )
    ''')
    
    # 创建项目表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_name TEXT NOT NULL,
            event_type TEXT NOT NULL,  -- '田径', '球类', '其他'
            gender_type TEXT NOT NULL,  -- '男子', '女子', '混合'
            unit TEXT NOT NULL,  -- 成绩单位，如 '秒', '米', '个'
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 创建成绩表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            event_id INTEGER NOT NULL,
            score REAL,  -- 数值型成绩，如时间、距离
            score_text TEXT,  -- 文本型成绩，如 '冠军'
            rank INTEGER,  -- 名次
            points INTEGER,  -- 积分
            is_record BOOLEAN DEFAULT 0,  -- 是否破纪录
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students (id),
            FOREIGN KEY (event_id) REFERENCES events (id)
        )
    ''')
    
    # 创建记录表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            record_value REAL,
            record_text TEXT,
            holder_name TEXT,
            holder_class TEXT,
            set_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events (id)
        )
    ''')
    
    # 插入示例数据
    insert_sample_data(cursor)
    
    conn.commit()
    conn.close()
    print("数据库初始化完成！")

def insert_sample_data(cursor):
    # 插入示例班级
    classes = [
        '高一(1)班', '高一(2)班', '高一(3)班',
        '高二(1)班', '高二(2)班', '高二(3)班',
        '高三(1)班', '高三(2)班', '高三(3)班'
    ]
    
    for class_name in classes:
        cursor.execute('''
            INSERT OR IGNORE INTO classes (class_name) VALUES (?)
        ''', (class_name,))
    
    # 插入示例项目
    events = [
        ('100米', '田径', '男子', '秒'),
        ('200米', '田径', '男子', '秒'),
        ('400米', '田径', '男子', '秒'),
        ('800米', '田径', '男子', '秒'),
        ('1500米', '田径', '男子', '秒'),
        ('跳远', '田径', '男子', '米'),
        ('跳高', '田径', '男子', '米'),
        ('铅球', '田径', '男子', '米'),
        ('100米', '田径', '女子', '秒'),
        ('200米', '田径', '女子', '秒'),
        ('400米', '田径', '女子', '秒'),
        ('800米', '田径', '女子', '秒'),
        ('1500米', '田径', '女子', '秒'),
        ('跳远', '田径', '女子', '米'),
        ('跳高', '田径', '女子', '米'),
        ('铅球', '田径', '女子', '米'),
        ('4x100米接力', '田径', '男子', '秒'),
        ('4x100米接力', '田径', '女子', '秒'),
        ('拔河', '其他', '混合', '局')
    ]
    
    for event in events:
        cursor.execute('''
            INSERT OR IGNORE INTO events (event_name, event_type, gender_type, unit)
            VALUES (?, ?, ?, ?)
        ''', event)

if __name__ == '__main__':
    init_database()