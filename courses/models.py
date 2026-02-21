from django.db import models
from django.utils.text import slugify

class Department(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='subjects')
    semester = models.IntegerField(choices=[(i, f'Semester {i}') for i in range(1, 9)])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.department.name} - Sem {self.semester})"

class Module(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='modules')
    number = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"Module {self.number}: {self.title} ({self.subject.name})"

class Content(models.Model):
    TYPE_CHOICES = [
        ('notes', 'Notes'),
        ('qa', 'Q & A'),
        ('qp', 'Question Papers'),
    ]
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='contents')
    content_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='course_contents/', blank=True, null=True)
    text_content = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.get_content_type_display()} - {self.title} ({self.module.subject.name})"
