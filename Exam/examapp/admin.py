from django.contrib import admin
from .models import Subject, Student, Question, TestResult

admin.site.register(Subject)
admin.site.register(Student)
admin.site.register(Question)
admin.site.register(TestResult)
