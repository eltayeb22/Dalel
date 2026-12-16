import sys, os
sys.path.insert(0, r"d:\academic_advisor")

from utils.transcript_parser import CourseRecord, StudentRecord

# Build student record matching the screenshot
courses_raw = [
    # code,            title,                                           hrs, grade, semester
    ('02-24-00101', 'Linear Algebra',                                   3, 'B',   'Fall 2024/2025'),
    ('02-24-00102', 'Calculus',                                         3, 'B',   'Spring 2024/2025'),
    ('02-24-00102', 'Calculus',                                         3, 'F',   'Fall 2024/2025'),
    ('02-24-00103', 'Introduction to Computer Systems',                 3, 'B',   'Fall 2024/2025'),
    ('02-24-00104', 'Introduction to Data Sciences',                    3, 'B',   'Fall 2024/2025'),
    ('02-24-00105', 'Programming I',                                    3, 'B',   'Fall 2024/2025'),
    ('02-24-00106', 'Probability and Statistics I',                     3, 'C',   'Spring 2024/2025'),
    ('02-24-00107', 'Discrete Structures',                              3, 'F',   'Spring 2024/2025'),
    ('02-24-00108', 'Data Structures and Algorithms',                   3, 'B+',  'Spring 2024/2025'),
    ('02-24-00109', 'Introduction to Artificial Intelligence',          3, 'C+',  'Spring 2024/2025'),
    ('02-24-00110', 'Programming II',                                   3, 'C-',  'Spring 2024/2025'),
    ('02-24-00201', 'Probability and Statistics II',                    3, 'B',   'Fall 2025/2026'),
    ('02-24-00202', 'Introduction to Databases',                        3, 'B',   'Summer 2024/2025'),
    ('02-24-00205', 'Machine Learning',                                 3, 'B',   'Spring 2025/2026'),
    ('02-24-00205', 'Machine Learning',                                 3, 'F',   'Summer 2024/2025'),
    ('02-24-00206', 'Data Mining and Analytics',                        3, 'C',   'Spring 2025/2026'),
    ('02-24-01202', 'Data Science Methodology',                         3, 'B+',  'Fall 2025/2026'),
    ('02-24-01203', 'Data Science Ethics and Software',                 3, 'A-',  'Spring 2025/2026'),
    ('02-24-01204', 'Regression Analysis',                              3, 'C',   'Spring 2025/2026'),
    ('02-24-01205', 'Field Training I',                                 2, 'A',   'Summer 2025/2026'),
    ('02000B001',   'Critical Thinking',                                2, 'B+',  'Fall 2025/2026'),
    ('02000B001',   'Critical Thinking',                                2, 'C',   'Fall 2024/2025'),
    ('HI000',       'Economy Sciences',                                 2, 'B+',  'Fall 2025/2026'),
    ('HI001',       'Fitness',                                          2, 'B+',  'Fall 2025/2026'),
    ('Mat110',      'MathO',                                            0, 'F',   'Fall 2024/2025'),
]

completed = []
for code, title, hrs, grade, sem in courses_raw:
    c = CourseRecord(course_code=code, course_title=title, credit_hours=hrs, grade=grade, semester=sem)
    c.points = c.calculate_points()
    c.passed  = c.check_passed()
    completed.append(c)

rec = StudentRecord(
    student_id='TEST', student_name='Test', major='DS',
    academic_level=1, current_gpa=0, total_completed_credits=0,
    total_quality_points=0, completed_courses=completed
)
rec.recalculate_academic_metrics()

print(f"GPA            : {rec.current_gpa}")
print(f"Quality Points : {rec.total_quality_points}")
print(f"Completed Hrs  : {rec.total_completed_credits}")
print(f"Academic Level : {rec.academic_level}")
print(f"Target GPA     : 2.0355")
print(f"Delta          : {rec.current_gpa - 2.0355:.4f}")
print()

unique = rec.get_latest_unique_courses()
print(f"Unique courses : {len(unique)}")
print()
for code, c in sorted(unique.items()):
    flag = "  <-- EXCLUDED (F)" if not c.passed else ""
    print(f"  {code:22s}  {c.grade:4s}  {c.credit_hours}cr  {c.points:.3f}pts{flag}")

# How many quality points would we need?
target_qp = 2.0355 * rec.total_completed_credits
print(f"\nNeeded QP for GPA=2.0355 on {rec.total_completed_credits} credits: {target_qp:.4f}")
print(f"Current QP: {rec.total_quality_points:.4f}")
print(f"Missing QP: {target_qp - rec.total_quality_points:.4f}")
