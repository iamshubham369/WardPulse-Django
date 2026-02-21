from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CampaignViewSet, CampaignListView, CampaignDetailView

router = DefaultRouter()
router.register(r'campaigns', CampaignViewSet, basename='campaign')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', CampaignListView.as_view(), name='campaign-list'),
    path('<slug:slug>/', CampaignDetailView.as_view(), name='campaign-detail'),
]
