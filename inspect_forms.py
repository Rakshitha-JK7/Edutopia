import os
import pymysql
pymysql.install_as_MySQLdb()
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vtu_study.settings')
django.setup()

import pymysql
pymysql.install_as_MySQLdb()

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

print("UserCreationForm fields:")
form = UserCreationForm()
for name, field in form.fields.items():
    print(f"  {name}: {field.label}")

print("\nAuthenticationForm fields:")
form = AuthenticationForm()
for name, field in form.fields.items():
    print(f"  {name}: {field.label}")
