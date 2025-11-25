from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Project, DailyReport, Labour, LabourAttendance

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'mobile')}),
    )

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('project_code', 'name', 'client_name', 'status', 'site_incharge', 'start_date')
    list_filter = ('status', 'building_type')
    search_fields = ('project_code', 'name', 'client_name')
    raw_id_fields = ('site_incharge',)

@admin.register(DailyReport)
class DailyReportAdmin(admin.ModelAdmin):
    list_display = ('project', 'report_date', 'user', 'work_done_preview')
    list_filter = ('report_date', 'project')
    search_fields = ('project__project_code', 'work_done')
    
    def work_done_preview(self, obj):
        return obj.work_done[:50] + '...' if len(obj.work_done) > 50 else obj.work_done
    work_done_preview.short_description = 'Work Done'

@admin.register(Labour)
class LabourAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'mobile', 'daily_rate')
    list_filter = ('category',)
    search_fields = ('name', 'mobile')

@admin.register(LabourAttendance)
class LabourAttendanceAdmin(admin.ModelAdmin):
    list_display = ('labour', 'project', 'date', 'status', 'amount')
    list_filter = ('date', 'status', 'project')
    search_fields = ('labour__name', 'project__project_code')