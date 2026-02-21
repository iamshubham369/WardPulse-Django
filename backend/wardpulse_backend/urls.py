from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core.frontend_views import LandingView, HomeView, LoginView, RegisterView, ReportIssueView, AdminAnalyticsDashboardView, WardPerformanceDashboardView, IssueDetailView, ContractorDashboardView, ProjectListView, ProjectDetailView, ProfileView, GISDashboardView, logout_view

urlpatterns = [
    path('', LandingView.as_view(), name='landing'),
    path('logout/', logout_view, name='logout'),
    path('feed/', HomeView.as_view(), name='home'),
    path('profile/', ProfileView.as_view(), name='profile_page'),
    path('login/', LoginView.as_view(), name='login_page'),
    path('register/', RegisterView.as_view(), name='register_page'),
    path('report/', ReportIssueView.as_view(), name='report_issue'),
    path('dashboard/admin/', AdminAnalyticsDashboardView.as_view(), name='admin_dashboard'),
    path('dashboard/authority/', WardPerformanceDashboardView.as_view(), name='ward_dashboard'),
    path('dashboard/gis/', GISDashboardView.as_view(), name='gis_dashboard'),
    path('dashboard/contractor/', ContractorDashboardView.as_view(), name='contractor_dashboard'),
    path('issues/<int:pk>/', IssueDetailView.as_view(), name='issue_detail'),
    path('projects/', ProjectListView.as_view(), name='project_list'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
    path('api/issues/', include('issues.urls')),
    path('api/analytics/', include('analytics.urls')),
    path('api/projects/', include('projects.urls')),
    path('campaigns/', include('campaigns.urls')),
    path('api/gis/', include('geo_intelligence.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
