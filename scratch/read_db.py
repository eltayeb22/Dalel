import sqlite3, json, sys

conn = sqlite3.connect(r"d:\academic_advisor\data\advisor.db")
cur = conn.cursor()

cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tables:", [r[0] for r in cur.fetchall()])

cur.execute("SELECT id, email, student_id FROM users LIMIT 5")
users = cur.fetchall()
print("Users:", users)

for uid, email, sid in users:
    cur.execute("SELECT student_record FROM users WHERE id=?", (uid,))
    row = cur.fetchone()
    if row and row[0]:
        try:
            rec = json.loads(row[0])
            courses = rec.get("completed_courses", [])
            print(f"\nUser {uid} ({email}): {len(courses)} courses")
            total_qp = 0
            total_att = 0
            for c in courses:
                g = c.get("grade","")
                cr = c.get("credit_hours", 0)
                pts = c.get("points") or 0
                total_qp += pts
                total_att += cr
                print(f"  {c['course_code']:22s} {g:4s} {cr}cr pts={pts:.3f}")
            print(f"  --> Total QP={total_qp:.3f}, Total attempted={total_att}, GPA={total_qp/total_att if total_att else 0:.4f}")
        except Exception as e:
            print("  Error:", e)

conn.close()
