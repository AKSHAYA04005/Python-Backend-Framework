# Run with: python manage.py shell < orm_queries.py
# Task 2: Django ORM queries (steps 16-20)

from courses.models import Department, Course, Student
from django.db.models import Count, F
from django import db

# 16. Create sample data
cs = Department.objects.create(name='Computer Science', head_of_dept='Dr. Rao', budget=500000)
ece = Department.objects.create(name='Electronics', head_of_dept='Dr. Iyer', budget=400000)

Course.objects.create(name='Data Structures', code='CS101', credits=4, department=cs)
Course.objects.create(name='Operating Systems', code='CS102', credits=4, department=cs)
Course.objects.create(name='DBMS', code='CS103', credits=3, department=cs)
Course.objects.create(name='Digital Circuits', code='ECE101', credits=3, department=ece)

Student.objects.create(first_name='Femilin', last_name='A', email='femilin@college.edu', department=cs, enrollment_year=2023)
Student.objects.create(first_name='Hari', last_name='Dharshini', email='hari@college.edu', department=cs, enrollment_year=2023)
Student.objects.create(first_name='Arjun', last_name='K', email='arjun@college.edu', department=ece, enrollment_year=2023)
Student.objects.create(first_name='Divya', last_name='M', email='divya@college.edu', department=cs, enrollment_year=2024)
Student.objects.create(first_name='Karthik', last_name='S', email='karthik@college.edu', department=ece, enrollment_year=2024)

# 17. Filter courses by department name (double underscore traverses FK)
cs_courses = Course.objects.filter(department__name='Computer Science')
print('CS courses:', list(cs_courses))

# 18. Annotate course count per department
dept_counts = Department.objects.annotate(course_count=Count('course')).values('name', 'course_count')
print('Course count per dept:', list(dept_counts))

# 19. select_related to fetch students + department in one query
db.reset_queries()
students = list(Student.objects.select_related('department').all())
print('Students with dept (1 query):', [(s.first_name, s.department.name) for s in students])
print('Query count:', len(db.connection.queries))

# 20. Bump all department budgets by 10% using F() - calculated in DB, not Python
Department.objects.update(budget=F('budget') * 1.1)
print('Updated budgets:', list(Department.objects.values('name', 'budget')))

# 25. Enrollments + verify unique_together constraint
from courses.models import Enrollment
from django.db import IntegrityError, transaction

s1 = Student.objects.get(email='femilin@college.edu')
c1 = Course.objects.get(code='CS101')

Enrollment.objects.create(student=s1, course=c1)
print('First enrollment created OK')

try:
    with transaction.atomic():
        Enrollment.objects.create(student=s1, course=c1)
except IntegrityError as e:
    print('Duplicate enrollment correctly rejected:', type(e).__name__)
