import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vtu_study.settings')
django.setup()

from accounts.models import User, Partner
from django.core.management import call_command

def seed_data():
    # Create Admin
    admin_email = 'admin@example.com'
    if not User.objects.filter(email=admin_email).exists():
        admin = User.objects.create_superuser(
            username='admin',
            email=admin_email,
            password='adminpassword',
            role='admin',
            full_name='System Administrator'
        )
        print(f"Admin created: {admin_email}")
    else:
        print("Admin already exists.")

    # Create Partners
    partners_data = [
        {'username': 'partner1', 'email': 'partner1@example.com', 'full_name': 'Partner One', 'code': 'PARTNER1', 'company': 'Partner Co 1'},
        {'username': 'partner2', 'email': 'partner2@example.com', 'full_name': 'Partner Two', 'code': 'PARTNER2', 'company': 'Partner Co 2'},
    ]

    for data in partners_data:
        if not User.objects.filter(username=data['username']).exists():
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password='partnerpassword',
                role='partner',
                full_name=data['full_name'],
                is_active=True
            )
            Partner.objects.create(
                user=user,
                referral_code=data['code'],
                company_name=data['company']
            )
            print(f"Partner created: {data['username']} with code {data['code']}")
        else:
            print(f"Partner {data['username']} already exists.")

if __name__ == "__main__":
    seed_data()
