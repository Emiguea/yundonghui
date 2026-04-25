import tkinter as tk
from tkinter import ttk, messagebox
from database import init_database
from data_operations import DataOperations
import os
import math


def safe_float_parse(s, min_value=None, max_value=None):
    """
    安全地解析浮点数，处理各种边界情况
    
    参数:
        s: 要解析的字符串
        min_value: 允许的最小值（可选）
        max_value: 允许的最大值（可选）
    
    返回:
        解析成功返回浮点数，失败返回 None
    """
    if not s or not isinstance(s, str):
        return None
    
    s = s.strip()
    if not s:
        return None
    
    # 检查是否有多个小数点（无效格式）
    if s.count('.') > 1:
        return None
    
    # 尝试解析
    try:
        value = float(s)
        
        # 检查是否是无穷大或 NaN
        if math.isinf(value) or math.isnan(value):
            return None
        
        # 检查范围
        if min_value is not None and value < min_value:
            return None
        if max_value is not None and value > max_value:
            return None
        
        return value
    except (ValueError, OverflowError):
        return None


def safe_int_parse(s, min_value=None, max_value=None):
    """
    安全地解析整数，处理各种边界情况
    
    参数:
        s: 要解析的字符串
        min_value: 允许的最小值（可选）
        max_value: 允许的最大值（可选）
    
    返回:
        解析成功返回整数，失败返回 None
    """
    if not s or not isinstance(s, str):
        return None
    
    s = s.strip()
    if not s:
        return None
    
    # 检查是否包含小数点（整数不应该有小数点）
    if '.' in s:
        return None
    
    # 尝试解析
    try:
        value = int(s)
        
        # 检查范围
        if min_value is not None and value < min_value:
            return None
        if max_value is not None and value > max_value:
            return None
        
        return value
    except (ValueError, OverflowError):
        return None


class SportsMeetingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("学生运动会成绩管理系统")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # 初始化数据库
        if not os.path.exists('sports_meeting.db'):
            init_database()
        
        # 数据操作对象
        self.data_ops = DataOperations()
        
        # 创建主菜单
        self.create_menu()
        
        # 状态栏（先创建，因为标签页刷新会用到）
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        self.status_bar = ttk.Label(root, textvariable=self.status_var, relief='sunken', anchor='w')
        self.status_bar.pack(side='bottom', fill='x')
        
        # 创建标签页
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # 创建各个功能标签页
        self.create_class_tab()
        self.create_student_tab()
        self.create_event_tab()
        self.create_result_tab()
        self.create_search_tab()
        self.create_statistics_tab()
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="初始化数据库", command=self.init_db_menu)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.root.quit)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def create_class_tab(self):
        class_frame = ttk.Frame(self.notebook)
        self.notebook.add(class_frame, text="班级管理")
        
        # 输入区域
        input_frame = ttk.LabelFrame(class_frame, text="班级信息", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="班级名称:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.class_name_var = tk.StringVar()
        self.class_name_entry = ttk.Entry(input_frame, textvariable=self.class_name_var, width=30)
        self.class_name_entry.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        # 按钮区域
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=0, column=2, padx=20, pady=5)
        
        ttk.Button(button_frame, text="添加", command=self.add_class).pack(side='left', padx=5)
        ttk.Button(button_frame, text="修改", command=self.update_class).pack(side='left', padx=5)
        ttk.Button(button_frame, text="删除", command=self.delete_class).pack(side='left', padx=5)
        ttk.Button(button_frame, text="刷新", command=self.refresh_class_list).pack(side='left', padx=5)
        
        # 列表区域
        list_frame = ttk.LabelFrame(class_frame, text="班级列表", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('id', 'class_name')
        self.class_tree = ttk.Treeview(list_frame, columns=columns, show='headings', selectmode='browse')
        
        self.class_tree.heading('id', text='ID')
        self.class_tree.heading('class_name', text='班级名称')
        
        self.class_tree.column('id', width=50)
        self.class_tree.column('class_name', width=200)
        
        self.class_tree.pack(expand=True, fill='both')
        self.class_tree.bind('<<TreeviewSelect>>', self.on_class_select)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.class_tree.yview)
        self.class_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 刷新列表
        self.refresh_class_list()
    
    def create_student_tab(self):
        student_frame = ttk.Frame(self.notebook)
        self.notebook.add(student_frame, text="学生管理")
        
        # 输入区域
        input_frame = ttk.LabelFrame(student_frame, text="学生信息", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # 第一行
        ttk.Label(input_frame, text="姓名:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.student_name_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.student_name_var, width=20).grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="班级:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.student_class_var = tk.StringVar()
        self.student_class_combo = ttk.Combobox(input_frame, textvariable=self.student_class_var, width=20, state='readonly')
        self.student_class_combo.grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="性别:").grid(row=0, column=4, padx=5, pady=5, sticky='w')
        self.student_gender_var = tk.StringVar(value="男")
        gender_frame = ttk.Frame(input_frame)
        gender_frame.grid(row=0, column=5, padx=5, pady=5, sticky='w')
        ttk.Radiobutton(gender_frame, text="男", variable=self.student_gender_var, value="男").pack(side='left')
        ttk.Radiobutton(gender_frame, text="女", variable=self.student_gender_var, value="女").pack(side='left')
        
        # 按钮区域
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=0, column=6, padx=20, pady=5)
        
        ttk.Button(button_frame, text="添加", command=self.add_student).pack(side='left', padx=5)
        ttk.Button(button_frame, text="修改", command=self.update_student).pack(side='left', padx=5)
        ttk.Button(button_frame, text="删除", command=self.delete_student).pack(side='left', padx=5)
        ttk.Button(button_frame, text="刷新", command=self.refresh_student_list).pack(side='left', padx=5)
        
        # 列表区域
        list_frame = ttk.LabelFrame(student_frame, text="学生列表", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('id', 'student_name', 'class_name', 'gender')
        self.student_tree = ttk.Treeview(list_frame, columns=columns, show='headings', selectmode='browse')
        
        self.student_tree.heading('id', text='ID')
        self.student_tree.heading('student_name', text='姓名')
        self.student_tree.heading('class_name', text='班级')
        self.student_tree.heading('gender', text='性别')
        
        self.student_tree.column('id', width=50)
        self.student_tree.column('student_name', width=150)
        self.student_tree.column('class_name', width=150)
        self.student_tree.column('gender', width=80)
        
        self.student_tree.pack(expand=True, fill='both')
        self.student_tree.bind('<<TreeviewSelect>>', self.on_student_select)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.student_tree.yview)
        self.student_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 刷新数据
        self.refresh_class_combo()
        self.refresh_student_list()
    
    def create_event_tab(self):
        event_frame = ttk.Frame(self.notebook)
        self.notebook.add(event_frame, text="项目管理")
        
        # 输入区域
        input_frame = ttk.LabelFrame(event_frame, text="项目信息", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # 第一行
        ttk.Label(input_frame, text="项目名称:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.event_name_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.event_name_var, width=20).grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="项目类型:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.event_type_var = tk.StringVar()
        event_type_combo = ttk.Combobox(input_frame, textvariable=self.event_type_var, width=15, state='readonly')
        event_type_combo['values'] = ('田径', '球类', '其他')
        event_type_combo.grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="性别类型:").grid(row=0, column=4, padx=5, pady=5, sticky='w')
        self.event_gender_var = tk.StringVar()
        event_gender_combo = ttk.Combobox(input_frame, textvariable=self.event_gender_var, width=15, state='readonly')
        event_gender_combo['values'] = ('男子', '女子', '混合')
        event_gender_combo.grid(row=0, column=5, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="单位:").grid(row=0, column=6, padx=5, pady=5, sticky='w')
        self.event_unit_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.event_unit_var, width=10).grid(row=0, column=7, padx=5, pady=5, sticky='w')
        
        # 按钮区域
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=0, column=8, padx=20, pady=5)
        
        ttk.Button(button_frame, text="添加", command=self.add_event).pack(side='left', padx=5)
        ttk.Button(button_frame, text="修改", command=self.update_event).pack(side='left', padx=5)
        ttk.Button(button_frame, text="删除", command=self.delete_event).pack(side='left', padx=5)
        ttk.Button(button_frame, text="刷新", command=self.refresh_event_list).pack(side='left', padx=5)
        
        # 列表区域
        list_frame = ttk.LabelFrame(event_frame, text="项目列表", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('id', 'event_name', 'event_type', 'gender_type', 'unit')
        self.event_tree = ttk.Treeview(list_frame, columns=columns, show='headings', selectmode='browse')
        
        self.event_tree.heading('id', text='ID')
        self.event_tree.heading('event_name', text='项目名称')
        self.event_tree.heading('event_type', text='项目类型')
        self.event_tree.heading('gender_type', text='性别类型')
        self.event_tree.heading('unit', text='单位')
        
        self.event_tree.column('id', width=50)
        self.event_tree.column('event_name', width=150)
        self.event_tree.column('event_type', width=100)
        self.event_tree.column('gender_type', width=100)
        self.event_tree.column('unit', width=80)
        
        self.event_tree.pack(expand=True, fill='both')
        self.event_tree.bind('<<TreeviewSelect>>', self.on_event_select)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.event_tree.yview)
        self.event_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 刷新数据
        self.refresh_event_list()
    
    def create_result_tab(self):
        result_frame = ttk.Frame(self.notebook)
        self.notebook.add(result_frame, text="成绩管理")
        
        # 输入区域
        input_frame = ttk.LabelFrame(result_frame, text="成绩信息", padding=10)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # 第一行
        ttk.Label(input_frame, text="项目:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.result_event_var = tk.StringVar()
        self.result_event_combo = ttk.Combobox(input_frame, textvariable=self.result_event_var, width=25, state='readonly')
        self.result_event_combo.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="学生:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.result_student_var = tk.StringVar()
        self.result_student_combo = ttk.Combobox(input_frame, textvariable=self.result_student_var, width=25, state='readonly')
        self.result_student_combo.grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        # 第二行
        ttk.Label(input_frame, text="成绩:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.result_score_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.result_score_var, width=15).grid(row=1, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="名次:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.result_rank_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.result_rank_var, width=10).grid(row=1, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Label(input_frame, text="积分:").grid(row=1, column=4, padx=5, pady=5, sticky='w')
        self.result_points_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.result_points_var, width=10).grid(row=1, column=5, padx=5, pady=5, sticky='w')
        
        self.result_record_var = tk.BooleanVar()
        ttk.Checkbutton(input_frame, text="破纪录", variable=self.result_record_var).grid(row=1, column=6, padx=5, pady=5, sticky='w')
        
        # 按钮区域
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=1, column=7, padx=20, pady=5)
        
        ttk.Button(button_frame, text="添加", command=self.add_result).pack(side='left', padx=5)
        ttk.Button(button_frame, text="修改", command=self.update_result).pack(side='left', padx=5)
        ttk.Button(button_frame, text="删除", command=self.delete_result).pack(side='left', padx=5)
        ttk.Button(button_frame, text="刷新", command=self.refresh_result_list).pack(side='left', padx=5)
        
        # 列表区域
        list_frame = ttk.LabelFrame(result_frame, text="成绩列表", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('id', 'event_name', 'student_name', 'class_name', 'score', 'rank', 'points', 'is_record')
        self.result_tree = ttk.Treeview(list_frame, columns=columns, show='headings', selectmode='browse')
        
        self.result_tree.heading('id', text='ID')
        self.result_tree.heading('event_name', text='项目')
        self.result_tree.heading('student_name', text='姓名')
        self.result_tree.heading('class_name', text='班级')
        self.result_tree.heading('score', text='成绩')
        self.result_tree.heading('rank', text='名次')
        self.result_tree.heading('points', text='积分')
        self.result_tree.heading('is_record', text='破纪录')
        
        self.result_tree.column('id', width=50)
        self.result_tree.column('event_name', width=150)
        self.result_tree.column('student_name', width=100)
        self.result_tree.column('class_name', width=120)
        self.result_tree.column('score', width=80)
        self.result_tree.column('rank', width=60)
        self.result_tree.column('points', width=60)
        self.result_tree.column('is_record', width=60)
        
        self.result_tree.pack(expand=True, fill='both')
        self.result_tree.bind('<<TreeviewSelect>>', self.on_result_select)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.result_tree.yview)
        self.result_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 刷新数据
        self.refresh_event_combo()
        self.refresh_student_combo()
        self.refresh_result_list()
    
    def create_search_tab(self):
        search_frame = ttk.Frame(self.notebook)
        self.notebook.add(search_frame, text="查询检索")
        
        # 查询条件区域
        search_input_frame = ttk.LabelFrame(search_frame, text="查询条件", padding=10)
        search_input_frame.pack(fill='x', padx=10, pady=10)
        
        # 第一行
        ttk.Label(search_input_frame, text="姓名:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.search_name_var = tk.StringVar()
        ttk.Entry(search_input_frame, textvariable=self.search_name_var, width=20).grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(search_input_frame, text="班级:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.search_class_var = tk.StringVar()
        self.search_class_combo = ttk.Combobox(search_input_frame, textvariable=self.search_class_var, width=20, state='readonly')
        self.search_class_combo.grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Label(search_input_frame, text="项目:").grid(row=0, column=4, padx=5, pady=5, sticky='w')
        self.search_event_var = tk.StringVar()
        self.search_event_combo = ttk.Combobox(search_input_frame, textvariable=self.search_event_var, width=20, state='readonly')
        self.search_event_combo.grid(row=0, column=5, padx=5, pady=5, sticky='w')
        
        # 按钮区域
        button_frame = ttk.Frame(search_input_frame)
        button_frame.grid(row=0, column=6, padx=20, pady=5)
        
        ttk.Button(button_frame, text="查询", command=self.search_results).pack(side='left', padx=5)
        ttk.Button(button_frame, text="重置", command=self.reset_search).pack(side='left', padx=5)
        ttk.Button(button_frame, text="显示全部", command=self.show_all_results).pack(side='left', padx=5)
        
        # 结果列表区域
        list_frame = ttk.LabelFrame(search_frame, text="查询结果", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('id', 'event_name', 'student_name', 'class_name', 'score', 'rank', 'points', 'is_record')
        self.search_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        self.search_tree.heading('id', text='ID')
        self.search_tree.heading('event_name', text='项目')
        self.search_tree.heading('student_name', text='姓名')
        self.search_tree.heading('class_name', text='班级')
        self.search_tree.heading('score', text='成绩')
        self.search_tree.heading('rank', text='名次')
        self.search_tree.heading('points', text='积分')
        self.search_tree.heading('is_record', text='破纪录')
        
        self.search_tree.column('id', width=50)
        self.search_tree.column('event_name', width=150)
        self.search_tree.column('student_name', width=100)
        self.search_tree.column('class_name', width=120)
        self.search_tree.column('score', width=80)
        self.search_tree.column('rank', width=60)
        self.search_tree.column('points', width=60)
        self.search_tree.column('is_record', width=60)
        
        self.search_tree.pack(expand=True, fill='both')
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.search_tree.yview)
        self.search_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 刷新下拉框
        self.refresh_search_combos()
    
    def create_statistics_tab(self):
        stats_frame = ttk.Frame(self.notebook)
        self.notebook.add(stats_frame, text="统计分析")
        
        # 创建三个子标签页
        stats_notebook = ttk.Notebook(stats_frame)
        stats_notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # 班级总分排名
        ranking_frame = ttk.Frame(stats_notebook)
        stats_notebook.add(ranking_frame, text="班级总分排名")
        
        # 按钮
        button_frame = ttk.Frame(ranking_frame)
        button_frame.pack(fill='x', padx=10, pady=10)
        ttk.Button(button_frame, text="刷新排名", command=self.refresh_ranking).pack(side='left', padx=5)
        
        # 排名列表
        list_frame = ttk.LabelFrame(ranking_frame, text="班级总分排名", padding=10)
        list_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('rank', 'class_name', 'total_points', 'total_results')
        self.ranking_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        self.ranking_tree.heading('rank', text='排名')
        self.ranking_tree.heading('class_name', text='班级')
        self.ranking_tree.heading('total_points', text='总积分')
        self.ranking_tree.heading('total_results', text='参赛项目数')
        
        self.ranking_tree.column('rank', width=80)
        self.ranking_tree.column('class_name', width=200)
        self.ranking_tree.column('total_points', width=100)
        self.ranking_tree.column('total_results', width=100)
        
        self.ranking_tree.pack(expand=True, fill='both')
        
        # 滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.ranking_tree.yview)
        self.ranking_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        
        # 破纪录情况
        record_frame = ttk.Frame(stats_notebook)
        stats_notebook.add(record_frame, text="破纪录情况")
        
        # 按钮
        button_frame2 = ttk.Frame(record_frame)
        button_frame2.pack(fill='x', padx=10, pady=10)
        ttk.Button(button_frame2, text="刷新", command=self.refresh_records).pack(side='left', padx=5)
        
        # 破纪录列表
        list_frame2 = ttk.LabelFrame(record_frame, text="破纪录情况", padding=10)
        list_frame2.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('event_name', 'student_name', 'class_name', 'score', 'rank', 'points')
        self.record_tree = ttk.Treeview(list_frame2, columns=columns, show='headings')
        
        self.record_tree.heading('event_name', text='项目')
        self.record_tree.heading('student_name', text='姓名')
        self.record_tree.heading('class_name', text='班级')
        self.record_tree.heading('score', text='成绩')
        self.record_tree.heading('rank', text='名次')
        self.record_tree.heading('points', text='积分')
        
        self.record_tree.column('event_name', width=150)
        self.record_tree.column('student_name', width=100)
        self.record_tree.column('class_name', width=150)
        self.record_tree.column('score', width=100)
        self.record_tree.column('rank', width=80)
        self.record_tree.column('points', width=80)
        
        self.record_tree.pack(expand=True, fill='both')
        
        # 滚动条
        scrollbar2 = ttk.Scrollbar(list_frame2, orient='vertical', command=self.record_tree.yview)
        self.record_tree.configure(yscrollcommand=scrollbar2.set)
        scrollbar2.pack(side='right', fill='y')
        
        # 获奖人数汇总
        awards_frame = ttk.Frame(stats_notebook)
        stats_notebook.add(awards_frame, text="获奖人数汇总")
        
        # 按钮
        button_frame3 = ttk.Frame(awards_frame)
        button_frame3.pack(fill='x', padx=10, pady=10)
        ttk.Button(button_frame3, text="刷新", command=self.refresh_awards).pack(side='left', padx=5)
        
        # 获奖列表
        list_frame3 = ttk.LabelFrame(awards_frame, text="各班级获奖人数统计（前三名）", padding=10)
        list_frame3.pack(expand=True, fill='both', padx=10, pady=10)
        
        columns = ('class_name', 'gold_count', 'silver_count', 'bronze_count', 'total_awards')
        self.awards_tree = ttk.Treeview(list_frame3, columns=columns, show='headings')
        
        self.awards_tree.heading('class_name', text='班级')
        self.awards_tree.heading('gold_count', text='金牌数')
        self.awards_tree.heading('silver_count', text='银牌数')
        self.awards_tree.heading('bronze_count', text='铜牌数')
        self.awards_tree.heading('total_awards', text='总获奖数')
        
        self.awards_tree.column('class_name', width=150)
        self.awards_tree.column('gold_count', width=80)
        self.awards_tree.column('silver_count', width=80)
        self.awards_tree.column('bronze_count', width=80)
        self.awards_tree.column('total_awards', width=100)
        
        self.awards_tree.pack(expand=True, fill='both')
        
        # 滚动条
        scrollbar3 = ttk.Scrollbar(list_frame3, orient='vertical', command=self.awards_tree.yview)
        self.awards_tree.configure(yscrollcommand=scrollbar3.set)
        scrollbar3.pack(side='right', fill='y')
        
        # 刷新统计数据
        self.refresh_ranking()
        self.refresh_records()
        self.refresh_awards()
    
    # 班级操作函数
    def refresh_class_list(self):
        # 清空列表
        for item in self.class_tree.get_children():
            self.class_tree.delete(item)
        
        # 获取数据
        classes = self.data_ops.get_all_classes()
        for cls in classes:
            self.class_tree.insert('', 'end', values=(cls['id'], cls['class_name']))
        
        self.status_var.set(f"已加载 {len(classes)} 个班级")
    
    def on_class_select(self, event):
        selection = self.class_tree.selection()
        if selection:
            item = self.class_tree.item(selection[0])
            values = item['values']
            if values:
                self.class_name_var.set(values[1])
    
    def add_class(self):
        class_name = self.class_name_var.get().strip()
        if not class_name:
            messagebox.showwarning("警告", "请输入班级名称")
            return
        
        result = self.data_ops.add_class(class_name)
        if result:
            messagebox.showinfo("成功", f"班级 {class_name} 添加成功")
            self.refresh_class_list()
            self.class_name_var.set("")
            self.refresh_class_combo()
        else:
            messagebox.showerror("错误", "班级添加失败，可能已存在")
    
    def update_class(self):
        selection = self.class_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要修改的班级")
            return
        
        class_name = self.class_name_var.get().strip()
        if not class_name:
            messagebox.showwarning("警告", "请输入班级名称")
            return
        
        item = self.class_tree.item(selection[0])
        class_id = item['values'][0]
        
        result = self.data_ops.update_class(class_id, class_name)
        if result:
            messagebox.showinfo("成功", "班级修改成功")
            self.refresh_class_list()
            self.refresh_class_combo()
        else:
            messagebox.showerror("错误", "班级修改失败")
    
    def delete_class(self):
        selection = self.class_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的班级")
            return
        
        item = self.class_tree.item(selection[0])
        class_id = item['values'][0]
        class_name = item['values'][1]
        
        confirm = messagebox.askyesno("确认", f"确定要删除班级 {class_name} 吗？\n注意：该班级下的学生也将被删除")
        if confirm:
            result = self.data_ops.delete_class(class_id)
            if result:
                messagebox.showinfo("成功", "班级删除成功")
                self.refresh_class_list()
                self.refresh_class_combo()
            else:
                messagebox.showerror("错误", "班级删除失败")
    
    # 学生操作函数
    def refresh_class_combo(self):
        classes = self.data_ops.get_all_classes()
        self.class_dict = {cls['class_name']: cls['id'] for cls in classes}
        self.student_class_combo['values'] = list(self.class_dict.keys())
        if self.class_dict:
            self.student_class_combo.set(list(self.class_dict.keys())[0])
    
    def refresh_student_list(self):
        # 清空列表
        for item in self.student_tree.get_children():
            self.student_tree.delete(item)
        
        # 获取数据
        students = self.data_ops.get_all_students()
        for student in students:
            self.student_tree.insert('', 'end', values=(
                student['id'], student['student_name'], 
                student['class_name'], student['gender']
            ))
        
        self.status_var.set(f"已加载 {len(students)} 个学生")
    
    def on_student_select(self, event):
        selection = self.student_tree.selection()
        if selection:
            item = self.student_tree.item(selection[0])
            values = item['values']
            if values:
                self.student_name_var.set(values[1])
                self.student_class_var.set(values[2])
                self.student_gender_var.set(values[3])
    
    def add_student(self):
        name = self.student_name_var.get().strip()
        class_name = self.student_class_var.get()
        gender = self.student_gender_var.get()
        
        if not name:
            messagebox.showwarning("警告", "请输入学生姓名")
            return
        if not class_name:
            messagebox.showwarning("警告", "请选择班级")
            return
        
        class_id = self.class_dict.get(class_name)
        if not class_id:
            messagebox.showerror("错误", "无效的班级")
            return
        
        result = self.data_ops.add_student(name, class_id, gender)
        if result:
            messagebox.showinfo("成功", f"学生 {name} 添加成功")
            self.refresh_student_list()
            self.student_name_var.set("")
            self.refresh_student_combo()
        else:
            messagebox.showerror("错误", "学生添加失败")
    
    def update_student(self):
        selection = self.student_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要修改的学生")
            return
        
        name = self.student_name_var.get().strip()
        class_name = self.student_class_var.get()
        gender = self.student_gender_var.get()
        
        if not name:
            messagebox.showwarning("警告", "请输入学生姓名")
            return
        if not class_name:
            messagebox.showwarning("警告", "请选择班级")
            return
        
        class_id = self.class_dict.get(class_name)
        if not class_id:
            messagebox.showerror("错误", "无效的班级")
            return
        
        item = self.student_tree.item(selection[0])
        student_id = item['values'][0]
        
        result = self.data_ops.update_student(student_id, name, class_id, gender)
        if result:
            messagebox.showinfo("成功", "学生信息修改成功")
            self.refresh_student_list()
            self.refresh_student_combo()
        else:
            messagebox.showerror("错误", "学生信息修改失败")
    
    def delete_student(self):
        selection = self.student_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的学生")
            return
        
        item = self.student_tree.item(selection[0])
        student_id = item['values'][0]
        student_name = item['values'][1]
        
        confirm = messagebox.askyesno("确认", f"确定要删除学生 {student_name} 吗？")
        if confirm:
            result = self.data_ops.delete_student(student_id)
            if result:
                messagebox.showinfo("成功", "学生删除成功")
                self.refresh_student_list()
                self.refresh_student_combo()
            else:
                messagebox.showerror("错误", "学生删除失败")
    
    # 项目操作函数
    def refresh_event_list(self):
        # 清空列表
        for item in self.event_tree.get_children():
            self.event_tree.delete(item)
        
        # 获取数据
        events = self.data_ops.get_all_events()
        for event in events:
            self.event_tree.insert('', 'end', values=(
                event['id'], event['event_name'], 
                event['event_type'], event['gender_type'], event['unit']
            ))
        
        self.status_var.set(f"已加载 {len(events)} 个项目")
    
    def on_event_select(self, event):
        selection = self.event_tree.selection()
        if selection:
            item = self.event_tree.item(selection[0])
            values = item['values']
            if values:
                self.event_name_var.set(values[1])
                self.event_type_var.set(values[2])
                self.event_gender_var.set(values[3])
                self.event_unit_var.set(values[4])
    
    def add_event(self):
        name = self.event_name_var.get().strip()
        event_type = self.event_type_var.get()
        gender_type = self.event_gender_var.get()
        unit = self.event_unit_var.get().strip()
        
        if not name:
            messagebox.showwarning("警告", "请输入项目名称")
            return
        if not event_type:
            messagebox.showwarning("警告", "请选择项目类型")
            return
        if not gender_type:
            messagebox.showwarning("警告", "请选择性别类型")
            return
        if not unit:
            messagebox.showwarning("警告", "请输入单位")
            return
        
        result = self.data_ops.add_event(name, event_type, gender_type, unit)
        if result:
            messagebox.showinfo("成功", f"项目 {name} 添加成功")
            self.refresh_event_list()
            self.event_name_var.set("")
            self.event_type_var.set("")
            self.event_gender_var.set("")
            self.event_unit_var.set("")
            self.refresh_event_combo()
        else:
            messagebox.showerror("错误", "项目添加失败")
    
    def update_event(self):
        selection = self.event_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要修改的项目")
            return
        
        name = self.event_name_var.get().strip()
        event_type = self.event_type_var.get()
        gender_type = self.event_gender_var.get()
        unit = self.event_unit_var.get().strip()
        
        if not name:
            messagebox.showwarning("警告", "请输入项目名称")
            return
        
        item = self.event_tree.item(selection[0])
        event_id = item['values'][0]
        
        result = self.data_ops.update_event(event_id, name, event_type, gender_type, unit)
        if result:
            messagebox.showinfo("成功", "项目信息修改成功")
            self.refresh_event_list()
            self.refresh_event_combo()
        else:
            messagebox.showerror("错误", "项目信息修改失败")
    
    def delete_event(self):
        selection = self.event_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的项目")
            return
        
        item = self.event_tree.item(selection[0])
        event_id = item['values'][0]
        event_name = item['values'][1]
        
        confirm = messagebox.askyesno("确认", f"确定要删除项目 {event_name} 吗？")
        if confirm:
            result = self.data_ops.delete_event(event_id)
            if result:
                messagebox.showinfo("成功", "项目删除成功")
                self.refresh_event_list()
                self.refresh_event_combo()
            else:
                messagebox.showerror("错误", "项目删除失败")
    
    # 成绩操作函数
    def refresh_event_combo(self):
        events = self.data_ops.get_all_events()
        self.event_dict = {f"{e['event_name']} ({e['gender_type']})": e['id'] for e in events}
        self.result_event_combo['values'] = list(self.event_dict.keys())
        if self.event_dict:
            self.result_event_combo.set(list(self.event_dict.keys())[0])
    
    def refresh_student_combo(self):
        students = self.data_ops.get_all_students()
        self.student_dict = {f"{s['student_name']} ({s['class_name']})": s['id'] for s in students}
        self.result_student_combo['values'] = list(self.student_dict.keys())
        if self.student_dict:
            self.result_student_combo.set(list(self.student_dict.keys())[0])
    
    def refresh_result_list(self):
        # 清空列表
        for item in self.result_tree.get_children():
            self.result_tree.delete(item)
        
        # 获取数据
        results = self.data_ops.get_all_results()
        for result in results:
            score_display = result['score'] if result['score'] is not None else result.get('score_text', '')
            is_record_display = "是" if result['is_record'] else "否"
            self.result_tree.insert('', 'end', values=(
                result['id'], f"{result['event_name']} ({result['gender_type']})", 
                result['student_name'], result['class_name'], 
                score_display, result['rank'] or '', 
                result['points'] or '', is_record_display
            ))
        
        self.status_var.set(f"已加载 {len(results)} 条成绩记录")
    
    def on_result_select(self, event):
        selection = self.result_tree.selection()
        if selection:
            item = self.result_tree.item(selection[0])
            values = item['values']
            if values:
                # 设置项目和学生
                event_display = values[1]
                student_display = f"{values[2]} ({values[3]})"
                
                if event_display in self.event_dict:
                    self.result_event_var.set(event_display)
                if student_display in self.student_dict:
                    self.result_student_var.set(student_display)
                
                # 设置其他字段
                self.result_score_var.set(str(values[4]) if values[4] else "")
                self.result_rank_var.set(str(values[5]) if values[5] else "")
                self.result_points_var.set(str(values[6]) if values[6] else "")
                self.result_record_var.set(values[7] == "是")
    
    def add_result(self):
        event_display = self.result_event_var.get()
        student_display = self.result_student_var.get()
        
        if not event_display or event_display not in self.event_dict:
            messagebox.showwarning("警告", "请选择项目")
            return
        if not student_display or student_display not in self.student_dict:
            messagebox.showwarning("警告", "请选择学生")
            return
        
        event_id = self.event_dict[event_display]
        student_id = self.student_dict[student_display]
        
        # 解析成绩（使用安全解析，允许负数以支持特殊项目）
        score_str = self.result_score_var.get().strip()
        score = safe_float_parse(score_str)
        
        # 解析名次（名次必须是正整数）
        rank_str = self.result_rank_var.get().strip()
        rank = safe_int_parse(rank_str, min_value=1)
        
        # 解析积分（积分必须是非负整数）
        points_str = self.result_points_var.get().strip()
        points = safe_int_parse(points_str, min_value=0)
        
        is_record = self.result_record_var.get()
        
        result = self.data_ops.add_result(
            student_id, event_id, score=score, rank=rank, 
            points=points, is_record=is_record
        )
        
        if result:
            messagebox.showinfo("成功", "成绩添加成功")
            self.refresh_result_list()
            self.result_score_var.set("")
            self.result_rank_var.set("")
            self.result_points_var.set("")
            self.result_record_var.set(False)
        else:
            messagebox.showerror("错误", "成绩添加失败")
    
    def update_result(self):
        selection = self.result_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要修改的成绩")
            return
        
        item = self.result_tree.item(selection[0])
        result_id = item['values'][0]
        
        # 解析成绩（使用安全解析，允许负数以支持特殊项目）
        score_str = self.result_score_var.get().strip()
        score = safe_float_parse(score_str)
        
        # 解析名次（名次必须是正整数）
        rank_str = self.result_rank_var.get().strip()
        rank = safe_int_parse(rank_str, min_value=1)
        
        # 解析积分（积分必须是非负整数）
        points_str = self.result_points_var.get().strip()
        points = safe_int_parse(points_str, min_value=0)
        
        is_record = self.result_record_var.get()
        
        result = self.data_ops.update_result(
            result_id, score=score, rank=rank, 
            points=points, is_record=is_record
        )
        
        if result:
            messagebox.showinfo("成功", "成绩修改成功")
            self.refresh_result_list()
        else:
            messagebox.showerror("错误", "成绩修改失败")
    
    def delete_result(self):
        selection = self.result_tree.selection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的成绩")
            return
        
        item = self.result_tree.item(selection[0])
        result_id = item['values'][0]
        
        confirm = messagebox.askyesno("确认", "确定要删除这条成绩记录吗？")
        if confirm:
            result = self.data_ops.delete_result(result_id)
            if result:
                messagebox.showinfo("成功", "成绩删除成功")
                self.refresh_result_list()
            else:
                messagebox.showerror("错误", "成绩删除失败")
    
    # 查询功能
    def refresh_search_combos(self):
        # 班级下拉框
        classes = self.data_ops.get_all_classes()
        class_values = [''] + [cls['class_name'] for cls in classes]
        self.search_class_combo['values'] = class_values
        self.search_class_combo.set('')
        
        # 项目下拉框
        events = self.data_ops.get_all_events()
        event_values = [''] + [e['event_name'] for e in events]
        self.search_event_combo['values'] = list(set(event_values))  # 去重
        self.search_event_combo.set('')
    
    def search_results(self):
        student_name = self.search_name_var.get().strip() or None
        class_name = self.search_class_var.get() or None
        event_name = self.search_event_var.get() or None
        
        # 清空列表
        for item in self.search_tree.get_children():
            self.search_tree.delete(item)
        
        # 查询
        results = self.data_ops.search_results(
            student_name=student_name,
            class_name=class_name,
            event_name=event_name
        )
        
        for result in results:
            score_display = result['score'] if result['score'] is not None else result.get('score_text', '')
            is_record_display = "是" if result['is_record'] else "否"
            self.search_tree.insert('', 'end', values=(
                result['id'], f"{result['event_name']} ({result['gender_type']})", 
                result['student_name'], result['class_name'], 
                score_display, result['rank'] or '', 
                result['points'] or '', is_record_display
            ))
        
        self.status_var.set(f"查询结果：共 {len(results)} 条记录")
        messagebox.showinfo("查询完成", f"找到 {len(results)} 条匹配记录")
    
    def reset_search(self):
        self.search_name_var.set("")
        self.search_class_var.set("")
        self.search_event_var.set("")
        
        # 清空列表
        for item in self.search_tree.get_children():
            self.search_tree.delete(item)
        
        self.status_var.set("查询条件已重置")
    
    def show_all_results(self):
        self.search_name_var.set("")
        self.search_class_var.set("")
        self.search_event_var.set("")
        
        # 清空列表
        for item in self.search_tree.get_children():
            self.search_tree.delete(item)
        
        # 获取所有数据
        results = self.data_ops.get_all_results()
        
        for result in results:
            score_display = result['score'] if result['score'] is not None else result.get('score_text', '')
            is_record_display = "是" if result['is_record'] else "否"
            self.search_tree.insert('', 'end', values=(
                result['id'], f"{result['event_name']} ({result['gender_type']})", 
                result['student_name'], result['class_name'], 
                score_display, result['rank'] or '', 
                result['points'] or '', is_record_display
            ))
        
        self.status_var.set(f"共 {len(results)} 条记录")
    
    # 统计功能
    def refresh_ranking(self):
        # 清空列表
        for item in self.ranking_tree.get_children():
            self.ranking_tree.delete(item)
        
        # 获取数据
        rankings = self.data_ops.get_class_scores_ranking()
        
        for i, rank in enumerate(rankings, 1):
            # 处理并列排名
            if i > 1 and rankings[i-2]['total_points'] == rank['total_points']:
                display_rank = f"并列第{i-1}名"
            else:
                display_rank = f"第{i}名"
            
            self.ranking_tree.insert('', 'end', values=(
                display_rank, rank['class_name'], 
                rank['total_points'], rank['total_results']
            ))
    
    def refresh_records(self):
        # 清空列表
        for item in self.record_tree.get_children():
            self.record_tree.delete(item)
        
        # 获取数据
        records = self.data_ops.get_record_breakers()
        
        for record in records:
            score_display = record['score'] if record['score'] is not None else record.get('score_text', '')
            self.record_tree.insert('', 'end', values=(
                f"{record['event_name']} ({record['gender_type']})", 
                record['student_name'], record['class_name'], 
                score_display, record['rank'] or '', record['points'] or ''
            ))
    
    def refresh_awards(self):
        # 清空列表
        for item in self.awards_tree.get_children():
            self.awards_tree.delete(item)
        
        # 获取数据
        awards = self.data_ops.get_awards_summary()
        
        for award in awards:
            self.awards_tree.insert('', 'end', values=(
                award['class_name'], award['gold_count'], 
                award['silver_count'], award['bronze_count'], 
                award['total_awards']
            ))
    
    # 菜单功能
    def init_db_menu(self):
        confirm = messagebox.askyesno("确认", "确定要初始化数据库吗？\n所有数据将被清空并重置为初始状态！")
        if confirm:
            init_database()
            messagebox.showinfo("成功", "数据库初始化完成")
            # 刷新所有数据
            self.refresh_class_list()
            self.refresh_class_combo()
            self.refresh_student_list()
            self.refresh_event_list()
            self.refresh_event_combo()
            self.refresh_student_combo()
            self.refresh_result_list()
            self.refresh_search_combos()
            self.refresh_ranking()
            self.refresh_records()
            self.refresh_awards()
    
    def show_about(self):
        messagebox.showinfo(
            "关于", 
            "学生运动会成绩管理系统 v1.0\n\n"
            "功能特点：\n"
            "- 班级、学生、项目信息管理\n"
            "- 成绩录入与维护\n"
            "- 多条件组合查询\n"
            "- 班级总分排名\n"
            "- 破纪录情况统计\n"
            "- 获奖人数汇总\n\n"
            "技术：Python + SQLite + Tkinter"
        )

def main():
    root = tk.Tk()
    
    # 设置样式
    style = ttk.Style()
    style.theme_use('clam')  # 使用clam主题，比默认主题更现代
    
    app = SportsMeetingApp(root)
    root.mainloop()

if __name__ == '__main__':
    main()