from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'app'

urlpatterns = [
    # Dashboard as home page (protected - requires login)
    path('', views.dashboard, name='dashboard'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(
        template_name='app/login.html',
        redirect_authenticated_user=True  # Redirects logged-in users to dashboard
    ), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(next_page='app:login'), name='logout'),
    
    # Projects
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
]