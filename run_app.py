import sys
import os

# 确保输出编码正确
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr.encoding != 'utf-8':
    sys.stderr.reconfigure(encoding='utf-8')

print("正在启动学生运动会成绩管理系统...")
print(f"Python版本: {sys.version}")
print(f"工作目录: {os.getcwd()}")

# 检查必要的文件
required_files = ['database.py', 'data_operations.py', 'main.py']
for file in required_files:
    if not os.path.exists(file):
        print(f"错误: 找不到文件 {file}")
        sys.exit(1)
    else:
        print(f"找到文件: {file}")

print("\n正在初始化数据库...")
try:
    from database import init_database
    init_database()
    print("数据库初始化完成")
except Exception as e:
    print(f"数据库初始化失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n正在启动图形界面...")
print("注意: 这将打开一个新窗口，请在桌面上查找")
print("如果窗口没有显示，请检查任务栏")

try:
    # 导入并运行主应用
    import main
    main.main()
except Exception as e:
    print(f"\n应用程序运行出错: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n应用程序已关闭")