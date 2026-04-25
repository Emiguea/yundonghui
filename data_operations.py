import sqlite3
from database import get_connection
from datetime import datetime

class DataOperations:
    def __init__(self):
        pass
    
    # 班级操作
    def add_class(self, class_name):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO classes (class_name) VALUES (?)
            ''', (class_name,))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    def get_all_classes(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM classes ORDER BY class_name')
        classes = cursor.fetchall()
        conn.close()
        return [dict(cls) for cls in classes]
    
    def update_class(self, class_id, class_name):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                UPDATE classes SET class_name = ? WHERE id = ?
            ''', (class_name, class_id))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    def delete_class(self, class_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM classes WHERE id = ?
        ''', (class_id,))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    # 学生操作
    def add_student(self, student_name, class_id, gender):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO students (student_name, class_id, gender) VALUES (?, ?, ?)
        ''', (student_name, class_id, gender))
        conn.commit()
        student_id = cursor.lastrowid
        conn.close()
        return student_id
    
    def get_all_students(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT s.*, c.class_name 
            FROM students s 
            JOIN classes c ON s.class_id = c.id 
            ORDER BY c.class_name, s.student_name
        ''')
        students = cursor.fetchall()
        conn.close()
        return [dict(student) for student in students]
    
    def get_students_by_class(self, class_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM students WHERE class_id = ? ORDER BY student_name
        ''', (class_id,))
        students = cursor.fetchall()
        conn.close()
        return [dict(student) for student in students]
    
    def update_student(self, student_id, student_name, class_id, gender):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE students SET student_name = ?, class_id = ?, gender = ? 
            WHERE id = ?
        ''', (student_name, class_id, gender, student_id))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    def delete_student(self, student_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM students WHERE id = ?
        ''', (student_id,))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    # 项目操作
    def add_event(self, event_name, event_type, gender_type, unit):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO events (event_name, event_type, gender_type, unit) 
            VALUES (?, ?, ?, ?)
        ''', (event_name, event_type, gender_type, unit))
        conn.commit()
        event_id = cursor.lastrowid
        conn.close()
        return event_id
    
    def get_all_events(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM events ORDER BY event_type, gender_type, event_name')
        events = cursor.fetchall()
        conn.close()
        return [dict(event) for event in events]
    
    def get_events_by_type(self, event_type):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM events WHERE event_type = ? ORDER by gender_type, event_name
        ''', (event_type,))
        events = cursor.fetchall()
        conn.close()
        return [dict(event) for event in events]
    
    def update_event(self, event_id, event_name, event_type, gender_type, unit):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE events SET event_name = ?, event_type = ?, gender_type = ?, unit = ? 
            WHERE id = ?
        ''', (event_name, event_type, gender_type, unit, event_id))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    def delete_event(self, event_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM events WHERE id = ?
        ''', (event_id,))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    # 成绩操作
    def add_result(self, student_id, event_id, score=None, score_text=None, rank=None, points=None, is_record=False):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO results (student_id, event_id, score, score_text, rank, points, is_record) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (student_id, event_id, score, score_text, rank, points, is_record))
        conn.commit()
        result_id = cursor.lastrowid
        conn.close()
        return result_id
    
    def get_all_results(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            ORDER BY e.event_type, e.gender_type, e.event_name, r.rank
        ''')
        results = cursor.fetchall()
        conn.close()
        return [dict(result) for result in results]
    
    def get_results_by_event(self, event_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            WHERE r.event_id = ?
            ORDER BY r.rank
        ''', (event_id,))
        results = cursor.fetchall()
        conn.close()
        return [dict(result) for result in results]
    
    def get_results_by_student(self, student_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            WHERE r.student_id = ?
            ORDER BY e.event_type, e.gender_type, e.event_name
        ''', (student_id,))
        results = cursor.fetchall()
        conn.close()
        return [dict(result) for result in results]
    
    def update_result(self, result_id, score=None, score_text=None, rank=None, points=None, is_record=None):
        conn = get_connection()
        cursor = conn.cursor()
        
        update_fields = []
        update_values = []
        
        if score is not None:
            update_fields.append('score = ?')
            update_values.append(score)
        if score_text is not None:
            update_fields.append('score_text = ?')
            update_values.append(score_text)
        if rank is not None:
            update_fields.append('rank = ?')
            update_values.append(rank)
        if points is not None:
            update_fields.append('points = ?')
            update_values.append(points)
        if is_record is not None:
            update_fields.append('is_record = ?')
            update_values.append(is_record)
        
        if not update_fields:
            conn.close()
            return False
        
        update_values.append(result_id)
        query = f'UPDATE results SET {", ".join(update_fields)} WHERE id = ?'
        
        cursor.execute(query, update_values)
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    def delete_result(self, result_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM results WHERE id = ?
        ''', (result_id,))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        return result
    
    # 高级查询功能
    def search_results(self, student_name=None, class_name=None, event_name=None, gender_type=None):
        conn = get_connection()
        cursor = conn.cursor()
        
        query = '''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            WHERE 1=1
        '''
        params = []
        
        if student_name:
            query += ' AND s.student_name LIKE ?'
            params.append(f'%{student_name}%')
        if class_name:
            query += ' AND c.class_name LIKE ?'
            params.append(f'%{class_name}%')
        if event_name:
            query += ' AND e.event_name LIKE ?'
            params.append(f'%{event_name}%')
        if gender_type:
            query += ' AND e.gender_type = ?'
            params.append(gender_type)
        
        query += ' ORDER BY c.class_name, s.student_name, e.event_name'
        
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
        return [dict(result) for result in results]
    
    # 统计分析功能
    def get_class_scores_ranking(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT c.id AS class_id, c.class_name, 
                   COALESCE(SUM(r.points), 0) AS total_points,
                   COUNT(DISTINCT r.id) AS total_results
            FROM classes c
            LEFT JOIN students s ON c.id = s.class_id
            LEFT JOIN results r ON s.id = r.student_id
            GROUP BY c.id, c.class_name
            ORDER BY total_points DESC
        ''')
        rankings = cursor.fetchall()
        conn.close()
        return [dict(rank) for rank in rankings]
    
    def get_record_breakers(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            WHERE r.is_record = 1
            ORDER BY e.event_type, e.gender_type, e.event_name
        ''')
        records = cursor.fetchall()
        conn.close()
        return [dict(record) for record in records]
    
    def get_awards_summary(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        # 按班级统计获奖人数（前3名）
        cursor.execute('''
            SELECT c.class_name, 
                   COUNT(CASE WHEN r.rank = 1 THEN 1 END) AS gold_count,
                   COUNT(CASE WHEN r.rank = 2 THEN 1 END) AS silver_count,
                   COUNT(CASE WHEN r.rank = 3 THEN 1 END) AS bronze_count,
                   COUNT(CASE WHEN r.rank <= 3 THEN 1 END) AS total_awards
            FROM classes c
            LEFT JOIN students s ON c.id = s.class_id
            LEFT JOIN results r ON s.id = r.student_id
            GROUP BY c.id, c.class_name
            ORDER BY total_awards DESC
        ''')
        awards = cursor.fetchall()
        conn.close()
        return [dict(award) for award in awards]
    
    def get_event_awards(self, event_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT r.*, s.student_name, c.class_name, e.event_name, e.gender_type, e.unit
            FROM results r
            JOIN students s ON r.student_id = s.id
            JOIN classes c ON s.class_id = c.id
            JOIN events e ON r.event_id = e.id
            WHERE r.event_id = ? AND r.rank <= 3
            ORDER BY r.rank
        ''', (event_id,))
        awards = cursor.fetchall()
        conn.close()
        return [dict(award) for award in awards]