from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from core.models import User, Ward
from issues.models import Issue, Rating
from django.db import models
from django.db.models import Count, Avg

class AdminAnalyticsView(APIView):
    permission_classes = [permissions.IsAuthenticated] # Should ideally be IsAdminUser

    def get(self, request):
        if request.user.role != 'ADMIN':
            return Response({'error': 'Unauthorized'}, status=403)
            
        data = {
            'total_users': User.objects.count(),
            'total_issues': Issue.objects.count(),
            'issues_by_status': Issue.objects.values('status').annotate(count=Count('id')),
            'top_contractors': User.objects.filter(role='CONTRACTOR').annotate(
                completed_count=Count('jobs', filter=models.Q(jobs__status='COMPLETED')),
                avg_rating=Avg('jobs__rating__score')
            ).order_by('-completed_count')[:5],
            'ward_stats': Ward.objects.annotate(issue_count=Count('issues')).values('name', 'issue_count')
        }
        return Response(data)

from django.views.generic import TemplateView
from django.utils import timezone

class WardPerformanceView(APIView):
    # ... existing implementation ...
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        if request.user.role != 'AUTHORITY' or not request.user.ward:
            return Response({'error': 'Unauthorized'}, status=403)
            
        ward = request.user.ward
        issues = Issue.objects.filter(ward=ward).order_by('-created_at')
        from issues.serializers import IssueSerializer
        from projects.models import Project
        from projects.serializers import ProjectSerializer
        
        projects = Project.objects.filter(ward=ward).order_by('-created_at')
        
        data = {
            'ward_name': ward.name,
            'total_issues': issues.count(),
            'new_issues': issues.filter(status='NEW').count(),
            'pending_issues': issues.filter(status='PENDING').count(),
            'in_progress_issues': issues.filter(status='IN_PROGRESS').count(),
            'completed_issues': issues.filter(status='COMPLETED').count(),
            'recent_issues': IssueSerializer(issues[:10], many=True, context={'request': request}).data,
            'projects': ProjectSerializer(projects, many=True).data
        }
        return Response(data)

class TransparencyReportView(TemplateView):
    template_name = 'analytics/transparency_report.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user.role != 'AUTHORITY' or not user.ward:
            return context # Or handle error
            
        ward = user.ward
        issues = Issue.objects.filter(ward=ward)
        
        context['ward'] = ward
        context['authority'] = user
        context['now'] = timezone.now()
        context['active_projects_count'] = 4 # Simulated/Fetch from projects app if needed
        context['performance_score'] = 82 # Simulated
        context['top_issues'] = issues.order_by('-priority')[:10]
        context['total_allocated'] = 145.50
        context['total_disbursed'] = 98.20
        context['utilization_rate'] = 68
        return context
