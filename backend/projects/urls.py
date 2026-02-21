from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, ProjectUpdateViewSet, InvoiceViewSet

router = DefaultRouter()
router.register(r'management', ProjectViewSet, basename='project')
router.register(r'updates', ProjectUpdateViewSet, basename='project-update')
router.register(r'invoices', InvoiceViewSet, basename='invoice')

urlpatterns = [
    path('items/', ProjectViewSet.as_view({'get': 'list'}), name='project-api-list'),
    path('items/<int:pk>/', ProjectViewSet.as_view({'get': 'retrieve'}), name='project-api-detail'),
    path('', include(router.urls)),
]
