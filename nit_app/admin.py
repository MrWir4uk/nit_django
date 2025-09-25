from django.contrib import admin
from .models import Subject, Teacher, Student, Clasgroup, Schedule
# Register your models here.

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(Clasgroup)
admin.site.register(Schedule)
