from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WardViewSet, IssueFeatureViewSet, InfrastructureViewSet

router = DefaultRouter()
router.register(r'wards', WardViewSet)
router.register(r'gis_issues', IssueFeatureViewSet)
router.register(r'infrastructure', InfrastructureViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
