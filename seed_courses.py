import os
import django
import sys

# Set up Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vtu_study.settings')
django.setup()

from courses.models import Department, Subject, Module, Content

def seed():
    # Create Departments
    cse, _ = Department.objects.get_or_create(name='Computer Science', slug='cse')
    ece, _ = Department.objects.get_or_create(name='Electronics', slug='ece')

    # Create a Subject
    maths, _ = Subject.objects.get_or_create(
        name='Engineering Mathematics - I',
        slug='maths-1',
        department=cse,
        semester=1
    )

    # Create Modules for Maths
    modules_data = [
        (1, 'Calculus', 'Introduction to limits, derivatives, and integrals.'),
        (2, 'Differential Equations', 'First order and higher order differential equations.'),
        (3, 'Linear Algebra', 'Matrices, determinants, and vector spaces.'),
    ]

    for num, title, desc in modules_data:
        module, _ = Module.objects.get_or_create(
            subject=maths,
            number=num,
            defaults={'title': title, 'description': desc}
        )

        # Create some sample content for each module
        Content.objects.get_or_create(
            module=module,
            content_type='notes',
            title=f'Notes for {title}',
            text_content=f'These are the detailed study notes for {title} in Module {num}.'
        )
        Content.objects.get_or_create(
            module=module,
            content_type='qa',
            title=f'Q&A for {title}',
            text_content=f'Q: What is the main focus of {title}?\nA: The main focus is understanding fundamental principles of mathematics in engineering.'
        )
        Content.objects.get_or_create(
            module=module,
            content_type='qp',
            title=f'Sample Question Paper 2025 - {title}',
            text_content=f'Question 1: Explain the concept of {title} in 100 words.'
        )

    print("Database seeded successfully!")

if __name__ == '__main__':
    seed()
