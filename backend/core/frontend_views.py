from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('landing')

from campaigns.models import Campaign

class LandingView(TemplateView):
    template_name = 'core/landing.html'
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('/feed/')
        context = self.get_context_data(**kwargs)
        context['campaigns'] = Campaign.objects.all()[:3]
        return self.render_to_response(context)

class HomeView(TemplateView):
    template_name = 'issues/feed.html'

class LoginView(TemplateView):
    template_name = 'core/login.html'
    def get(self, request, *args, **kwargs):
        # Allow entry if we are specifically forced to login (e.g. JWT expired or session=none)
        if request.user.is_authenticated and not any(k in request.GET for k in ['expired', 'session']):
            return redirect('/')
        return super().get(request, *args, **kwargs)

class RegisterView(TemplateView):
    template_name = 'core/register.html'
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated and not any(k in request.GET for k in ['expired', 'session']):
            return redirect('/')
        return super().get(request, *args, **kwargs)

class ReportIssueView(TemplateView):
    template_name = 'issues/report.html'

class AdminAnalyticsDashboardView(TemplateView):
    template_name = 'analytics/admin_dashboard.html'

class WardPerformanceDashboardView(TemplateView):
    template_name = 'analytics/ward_dashboard.html'

class IssueDetailView(TemplateView):
    template_name = 'issues/detail.html'

class ContractorDashboardView(TemplateView):
    template_name = 'issues/contractor_dashboard.html'

class ProjectListView(TemplateView):
    template_name = 'projects/list.html'

class ProjectDetailView(TemplateView):
    template_name = 'projects/detail.html'

class ProfileView(TemplateView):
    template_name = 'core/user_profile.html'

class GISDashboardView(TemplateView):
    template_name = 'gis/dashboard.html'
