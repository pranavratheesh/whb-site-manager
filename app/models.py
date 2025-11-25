from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('site_incharge', 'Site Incharge'),
        ('accounts', 'Accounts'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='site_incharge')
    mobile = models.CharField(max_length=15, blank=True, null=True)
    
    # Add related_name to avoid clash with default User model
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name="app_user_set",  # Changed related_name
        related_query_name="app_user",
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name="app_user_set",  # Changed related_name
        related_query_name="app_user",
    )
    
    def __str__(self):
        return f"{self.username} ({self.role})"

class Project(models.Model):
    STATUS_CHOICES = [
        ('planning', 'Planning'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('on_hold', 'On Hold'),
    ]
    
    BUILDING_TYPE_CHOICES = [
        ('g+1', 'G+1'),
        ('g+2', 'G+2'),
        ('villa', 'Villa'),
        ('renovation', 'Renovation'),
    ]
    
    PLOT_UNIT_CHOICES = [
        ('cent', 'Cent'),
        ('sqft', 'Square Feet'),
    ]
    
    project_code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    client_name = models.CharField(max_length=255)
    client_mobile = models.CharField(max_length=20)
    site_address = models.TextField()
    start_date = models.DateField(null=True, blank=True)
    target_completion_date = models.DateField(null=True, blank=True)
    contract_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    advance_received = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planning')
    site_incharge = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='projects')
    plot_size = models.FloatField(null=True, blank=True)
    plot_unit = models.CharField(max_length=10, choices=PLOT_UNIT_CHOICES, default='cent')
    building_type = models.CharField(max_length=20, choices=BUILDING_TYPE_CHOICES, null=True, blank=True)
    architect_name = models.CharField(max_length=255, blank=True, null=True)
    architect_mobile = models.CharField(max_length=20, blank=True, null=True)
    panchayat_approval = models.BooleanField(default=False)
    kseb_approval = models.BooleanField(default=False)
    water_approval = models.BooleanField(default=False)
    neighbour_issues = models.TextField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.project_code} - {self.name}"

class DailyReport(models.Model):
    STEEL_UNIT_CHOICES = [
        ('kg', 'Kilograms'),
        ('ton', 'Tons'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='daily_reports')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    report_date = models.DateField()
    work_done = models.TextField()
    masons = models.IntegerField(default=0)
    helpers = models.IntegerField(default=0)
    other_workers = models.IntegerField(default=0)
    other_workers_details = models.CharField(max_length=255, blank=True, null=True)
    cement_bags = models.IntegerField(default=0)
    sand_loads = models.FloatField(default=0)
    metal_loads = models.FloatField(default=0)
    bricks_nos = models.IntegerField(default=0)
    steel_qty = models.FloatField(default=0)
    steel_unit = models.CharField(max_length=10, choices=STEEL_UNIT_CHOICES, default='kg')
    machinery_used = models.CharField(max_length=255, blank=True, null=True)
    problems = models.TextField(blank=True, null=True)
    plan_for_tomorrow = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-report_date']
    
    def __str__(self):
        return f"Report for {self.project.project_code} - {self.report_date}"

class Labour(models.Model):
    CATEGORY_CHOICES = [
        ('mason', 'Mason'),
        ('helper', 'Helper'),
        ('carpenter', 'Carpenter'),
        ('steel_fixer', 'Steel Fixer'),
        ('painter', 'Painter'),
    ]
    
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.category})"

class LabourAttendance(models.Model):
    STATUS_CHOICES = [
        ('full', 'Full Day'),
        ('half', 'Half Day'),
        ('absent', 'Absent'),
    ]
    
    labour = models.ForeignKey(Labour, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='full')
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    advance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['labour', 'project', 'date']
    
    def __str__(self):
        return f"{self.labour.name} - {self.project.project_code} - {self.date}"