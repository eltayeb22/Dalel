import sqlite3, json, sys
sys.path.insert(0, r"d:\academic_advisor")
from config import GRADE_POINTS

conn = sqlite3.connect(r"d:\academic_advisor\data\advisor.db")
cur = conn.cursor()

# Update Probability and Statistics I from C to C-
cur.execute("""
    UPDATE student_courses
    SET grade = 'C-',
        points = ?,
        passed = 1,
        updated_at = CURRENT_TIMESTAMP
    WHERE course_code = '02-24-00106'
""", (GRADE_POINTS['C-'] * 3,))   # 1.666 * 3 = 4.998

print(f"Rows updated: {cur.rowcount}")
conn.commit()

# Verify
cur.execute("SELECT course_code, course_title, grade, points, credit_hours FROM student_courses WHERE course_code='02-24-00106'")
row = cur.fetchone()
print(f"After update: code={row[0]}, title={row[1]}, grade={row[2]}, pts={row[3]}, cr={row[4]}")

# Recalculate GPA from unique passed courses (F excluded)
from utils.transcript_parser import CourseRecord, StudentRecord

cur.execute("SELECT course_code, course_title, credit_hours, grade, semester, points, passed FROM student_courses")
db_rows = cur.fetchall()
conn.close()

completed = []
for code, title, cr, grade, sem, pts, passed in db_rows:
    c = CourseRecord(course_code=code, course_title=title, credit_hours=cr or 0,
                     grade=grade or '', semester=sem or '')
    c.points = c.calculate_points()
    c.passed  = c.check_passed()
    completed.append(c)

rec = StudentRecord(
    student_id='TEST', student_name='Test', major='DS',
    academic_level=1, current_gpa=0, total_completed_credits=0,
    total_quality_points=0, completed_courses=completed
)
rec.recalculate_academic_metrics()

print(f"\n=== After fix ===")
print(f"GPA            : {rec.current_gpa}  (target: 2.0355)")
print(f"Quality Points : {rec.total_quality_points}  (target: 113.988)")
print(f"Completed Hrs  : {rec.total_completed_credits}  (target: 56)")
print(f"Academic Level : {rec.academic_level}")
print(f"Match: {'✓ EXACT' if abs(rec.current_gpa - 2.0355) < 0.001 else '✗ off by ' + str(round(rec.current_gpa-2.0355,4))}")
