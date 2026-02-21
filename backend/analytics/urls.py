from django.urls import path
from .views import AdminAnalyticsView, WardPerformanceView, TransparencyReportView

urlpatterns = [
    path('admin/analytics/', AdminAnalyticsView.as_view(), name='admin-analytics'),
    path('ward/performance/', WardPerformanceView.as_view(), name='ward-performance'),
    path('ward/report/', TransparencyReportView.as_view(), name='transparency-report'),
]
