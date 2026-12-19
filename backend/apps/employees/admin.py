from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'full_name', 'email', 'department', 'position', 'employment_status']
    list_filter = ['employment_status', 'employment_type', 'department', 'hire_date']
    search_fields = ['employee_id', 'first_name', 'last_name', 'email']
    date_hierarchy = 'hire_date'
    readonly_fields = ['created_at', 'updated_at']
