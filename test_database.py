import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import init_database, get_connection
from data_operations import DataOperations

print("=== 测试数据库初始化 ===")
try:
    init_database()
    print("✓ 数据库初始化成功")
except Exception as e:
    print(f"✗ 数据库初始化失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n=== 测试数据操作 ===")
try:
    ops = DataOperations()
    
    # 测试获取班级
    print("\n测试获取班级...")
    classes = ops.get_all_classes()
    print(f"✓ 找到 {len(classes)} 个班级")
    for cls in classes[:3]:
        print(f"  - {cls['class_name']}")
    
    # 测试获取项目
    print("\n测试获取项目...")
    events = ops.get_all_events()
    print(f"✓ 找到 {len(events)} 个项目")
    for event in events[:3]:
        print(f"  - {event['event_name']} ({event['gender_type']})")
    
    # 测试添加学生
    print("\n测试添加学生...")
    if classes:
        first_class_id = classes[0]['id']
        student_id = ops.add_student("测试学生", first_class_id, "男")
        print(f"✓ 添加学生成功，ID: {student_id}")
        
        # 测试获取学生
        students = ops.get_all_students()
        print(f"✓ 找到 {len(students)} 个学生")
        
        # 测试删除学生
        result = ops.delete_student(student_id)
        print(f"✓ 删除学生成功: {result}")
    
    # 测试统计功能
    print("\n测试统计功能...")
    rankings = ops.get_class_scores_ranking()
    print(f"✓ 班级排名查询成功，共 {len(rankings)} 个班级")
    
    records = ops.get_record_breakers()
    print(f"✓ 破纪录查询成功，共 {len(records)} 条记录")
    
    awards = ops.get_awards_summary()
    print(f"✓ 获奖统计查询成功，共 {len(awards)} 个班级")
    
    print("\n=== 所有测试通过！ ===")
    
except Exception as e:
    print(f"✗ 测试失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n准备启动主应用程序...")