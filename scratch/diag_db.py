import sqlite3, sys
sys.path.insert(0, r"d:\academic_advisor")
from utils.transcript_parser import CourseRecord, StudentRecord

conn = sqlite3.connect(r"d:\academic_advisor\data\advisor.db")
cur = conn.cursor()

cur.execute("""
    SELECT course_code, course_title, credit_hours, grade, semester, points, passed, status
    FROM student_courses
    ORDER BY course_code, semester
""")
all_rows = cur.fetchall()
conn.close()
print(f"Total rows in DB: {len(all_rows)}\n")

for r in all_rows:
    code, title, cr, grade, sem, pts, passed_db, status = r
    code  = str(code  or "")
    title = str(title or "")
    cr    = int(cr    or 0)
    grade = str(grade or "")
    sem   = str(sem   or "")
    pts_f = float(pts  or 0)
    print(f"  {code:22s} | {grade:4s} | {cr}cr | {sem:25s} | pts={pts_f:.3f} | passed={passed_db} | status={status}")

print()

# Build and deduplicate
completed = []
for r in all_rows:
    code, title, cr, grade, sem, pts, passed_db, status = r
    c = CourseRecord(
        course_code=str(code or ""), course_title=str(title or ""),
        credit_hours=int(cr or 0), grade=str(grade or ""), semester=str(sem or "")
    )
    c.points = c.calculate_points()
    c.passed = c.check_passed()
    completed.append(c)

rec = StudentRecord(
    student_id="TEST", student_name="Test", major="DS",
    academic_level=1, current_gpa=0, total_completed_credits=0,
    total_quality_points=0, completed_courses=completed
)
rec.recalculate_academic_metrics()

unique = rec.get_latest_unique_courses()
print(f"Unique courses after dedup: {len(unique)}")
passed_u = [c for c in unique.values() if c.passed]
failed_u = [c for c in unique.values() if not c.passed]
print(f"Passed: {len(passed_u)} ({sum(c.credit_hours for c in passed_u)} cr)   Failed(excluded): {len(failed_u)} ({sum(c.credit_hours for c in failed_u)} cr)\n")
for code, c in sorted(unique.items()):
    flag = "  <-- F EXCLUDED" if not c.passed else ""
    print(f"  {code:22s} {c.grade:4s} {c.credit_hours}cr pts={c.points:.3f}  sem={c.semester}{flag}")

print(f"\nGPA = {rec.current_gpa}  (target: 2.0355)")
print(f"QP  = {rec.total_quality_points}  (target: 113.988)")
print(f"Hrs = {rec.total_completed_credits}  (target: 56)")
print(f"Match: {'YES ✓' if abs(rec.current_gpa - 2.0355) < 0.001 else 'NO — off by ' + str(round(rec.current_gpa - 2.0355, 4))}")
