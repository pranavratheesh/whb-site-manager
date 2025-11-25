

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Project, DailyReport, Labour, LabourAttendance
from .forms import ProjectForm, DailyReportForm, LabourForm, LabourAttendanceForm

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Project, DailyReport, Labour

@login_required
def dashboard(request):
    # Dashboard data
    total_projects = Project.objects.count()
    running_projects = Project.objects.filter(status='running').count()
    total_labours = Labour.objects.count()
    recent_reports = DailyReport.objects.all()[:5]
    
    context = {
        'total_projects': total_projects,
        'running_projects': running_projects,
        'total_labours': total_labours,
        'recent_reports': recent_reports,
    }
    return render(request, 'app/dashboard.html', context)

# All other views should have LoginRequiredMixin
class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'app/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'app/project_form.html'
    success_url = reverse_lazy('app:project_list')

class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'app/project_detail.html'

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'app/project_form.html'
    success_url = reverse_lazy('app:project_list')

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'app/project_confirm_delete.html'
    success_url = reverse_lazy('app:project_list')