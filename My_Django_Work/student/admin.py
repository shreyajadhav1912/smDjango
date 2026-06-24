from django.contrib import admin

# Register your models here.from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'course')
    search_fields = ('name', 'email')
    list_filter = ('course',)
from django.contrib import admin

admin.site.site_header = "Student Management System"
admin.site.site_title = "SMS Admin"
admin.site.index_title = "Welcome Administrator"