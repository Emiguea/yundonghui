import sys
import os

# 设置控制台输出编码
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())

print("Starting Sports Meeting Management System...")
print(f"Python version: {sys.version}")
print(f"Working directory: {os.getcwd()}")

# 检查必要文件
required_files = ['database.py', 'data_operations.py', 'main.py']
for file in required_files:
    if not os.path.exists(file):
        print(f"Error: Cannot find file {file}")
        sys.exit(1)
    else:
        print(f"Found file: {file}")

print("\nInitializing database...")
try:
    from database import init_database
    init_database()
    print("Database initialized successfully")
except Exception as e:
    print(f"Database initialization failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\nStarting GUI application...")
print("NOTE: A new window should open on your desktop.")
print("If you don't see it, please check your taskbar or press Alt+Tab.")
print("Close the window to exit the application.")

try:
    # Import and run the main application
    import main
    main.main()
    print("\nApplication closed successfully.")
except Exception as e:
    print(f"\nApplication error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\nDone.")