import sqlite3, json

conn = sqlite3.connect(r"d:\academic_advisor\data\advisor.db")
cur = conn.cursor()

# Schema of student_courses
cur.execute("PRAGMA table_info(student_courses)")
cols = cur.fetchall()
print("student_courses columns:", [c[1] for c in cols])

# Schema of users
cur.execute("PRAGMA table_info(users)")
ucols = cur.fetchall()
print("users columns:", [c[1] for c in ucols])

# Actual data
cur.execute("SELECT * FROM student_courses LIMIT 30")
rows = cur.fetchall()
col_names = [c[1] for c in cols]
print(f"\nstudent_courses ({len(rows)} rows):")
for r in rows:
    d = dict(zip(col_names, r))
    pts = d.get('points') or 0
    print(f"  {d.get('course_code',''):22s} {d.get('grade',''):4s} {d.get('credit_hours',0)}cr pts={float(pts):.3f}  sem={d.get('semester','')}")

# GPA stats
cur.execute("SELECT * FROM student_courses")
all_rows = cur.fetchall()
total_qp = sum(float(dict(zip(col_names, r)).get('points') or 0) for r in all_rows)
total_cr = sum(int(dict(zip(col_names, r)).get('credit_hours') or 0) for r in all_rows)
print(f"\nTotal rows: {len(all_rows)}, Total QP: {total_qp:.3f}, Total credits: {total_cr}")
print(f"Naive GPA (all rows): {total_qp/total_cr if total_cr else 0:.4f}")

conn.close()
