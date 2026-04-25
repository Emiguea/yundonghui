import sys
import os
import traceback

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=== 调试模式启动 ===")
print(f"Python版本: {sys.version}")
print(f"工作目录: {os.getcwd()}")
print(f"文件编码: {sys.getdefaultencoding()}")

# 测试导入
print("\n1. 测试导入模块...")
try:
    import tkinter as tk
    from tkinter import ttk, messagebox
    print("   ✓ tkinter 导入成功")
except Exception as e:
    print(f"   ✗ tkinter 导入失败: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    from database import init_database, get_connection
    print("   ✓ database 模块导入成功")
except Exception as e:
    print(f"   ✗ database 模块导入失败: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    from data_operations import DataOperations
    print("   ✓ data_operations 模块导入成功")
except Exception as e:
    print(f"   ✗ data_operations 模块导入失败: {e}")
    traceback.print_exc()
    sys.exit(1)

# 测试数据库
print("\n2. 测试数据库...")
try:
    init_database()
    print("   ✓ 数据库初始化成功")
    
    ops = DataOperations()
    classes = ops.get_all_classes()
    print(f"   ✓ 找到 {len(classes)} 个班级")
    
    events = ops.get_all_events()
    print(f"   ✓ 找到 {len(events)} 个项目")
    
    students = ops.get_all_students()
    print(f"   ✓ 找到 {len(students)} 个学生")
    
    results = ops.get_all_results()
    print(f"   ✓ 找到 {len(results)} 条成绩记录")
    
except Exception as e:
    print(f"   ✗ 数据库测试失败: {e}")
    traceback.print_exc()
    sys.exit(1)

# 测试简单Tkinter窗口
print("\n3. 测试简单Tkinter窗口...")
try:
    root = tk.Tk()
    root.title("测试窗口")
    root.geometry("400x300")
    
    label = ttk.Label(root, text="Tkinter 测试成功！\n点击按钮关闭此窗口", font=('Arial', 12))
    label.pack(pady=30)
    
    def on_close():
        print("   窗口正在关闭...")
        root.destroy()
    
    button = ttk.Button(root, text="关闭", command=on_close)
    button.pack(pady=20)
    
    # 添加关闭协议
    root.protocol("WM_DELETE_WINDOW", on_close)
    
    print("   ✓ Tkinter 窗口创建成功")
    print("   请在桌面上查找测试窗口，并点击关闭按钮继续...")
    print("   如果窗口没有显示，请检查任务栏或按Alt+Tab切换")
    
    # 运行主循环
    root.mainloop()
    print("   ✓ Tkinter 主循环正常结束")
    
except Exception as e:
    print(f"   ✗ Tkinter 测试失败: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n=== 所有测试通过！ ===")
print("\n现在尝试启动完整应用程序...")
print("注意：完整应用程序可能会在后台运行")
print("如果您看到任何错误，请告诉我")

# 尝试导入并运行main
try:
    print("\n4. 导入完整应用程序...")
    import main
    print("   ✓ main 模块导入成功")
    
    print("\n5. 启动完整应用程序...")
    print("   这将打开完整的学生运动会成绩管理系统")
    print("   请在桌面上查找应用程序窗口")
    print("   关闭窗口后程序将结束")
    
    main.main()
    
    print("\n✓ 完整应用程序已正常关闭")
    
except Exception as e:
    print(f"\n✗ 完整应用程序运行失败: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n=== 调试结束 ===")